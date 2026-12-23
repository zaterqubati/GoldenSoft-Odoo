package com.goldensoft.waiter;

import android.Manifest;
import android.app.Activity;
import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageManager;
import android.graphics.Color;
import android.media.AudioAttributes;
import android.media.RingtoneManager;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.VibrationEffect;
import android.os.Vibrator;
import android.view.WindowManager;
import android.webkit.CookieManager;
import android.webkit.JavascriptInterface;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import androidx.webkit.WebViewAssetLoader;

import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;

/**
 * Golden Soft waiter app. Pairs once with a code from the restaurant's server, then opens the
 * register on the server with the device's secret; the waiter picks his name and types his PIN there.
 */
public class MainActivity extends Activity {
    static final String HOME = "https://appassets.androidplatform.net/assets/index.html";
    static final String CHANNEL = "gs_ready";
    private WebView web;
    private SharedPreferences prefs;
    private int notifyId = 1;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        getWindow().setStatusBarColor(Color.parseColor("#1f1b16"));
        prefs = getSharedPreferences("waiter", Context.MODE_PRIVATE);
        makeChannel();
        if (Build.VERSION.SDK_INT >= 33 && checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) {
            requestPermissions(new String[]{Manifest.permission.POST_NOTIFICATIONS}, 1);
        }

        final WebViewAssetLoader loader = new WebViewAssetLoader.Builder()
                .addPathHandler("/assets/", new WebViewAssetLoader.AssetsPathHandler(this))
                .build();
        web = new WebView(this);
        setContentView(web);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setUserAgentString(s.getUserAgentString() + " GoldenSoftWaiter/1");
        CookieManager.getInstance().setAcceptCookie(true);
        CookieManager.getInstance().setAcceptThirdPartyCookies(web, true);
        web.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                return loader.shouldInterceptRequest(request.getUrl());
            }

            @Override
            public void onReceivedError(WebView view, WebResourceRequest request, WebResourceError error) {
                if (request.isForMainFrame()) {
                    view.loadUrl(HOME + "#offline");
                }
            }
        });
        web.addJavascriptInterface(new Bridge(), "GsWaiter");
        web.loadUrl(HOME);
    }

    private void makeChannel() {
        if (Build.VERSION.SDK_INT >= 26) {
            NotificationChannel ch = new NotificationChannel(CHANNEL, "الطلبات الجاهزة", NotificationManager.IMPORTANCE_HIGH);
            ch.enableVibration(true);
            ch.setVibrationPattern(new long[]{0, 400, 150, 400});
            ch.setSound(RingtoneManager.getDefaultUri(RingtoneManager.TYPE_NOTIFICATION),
                    new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_NOTIFICATION).build());
            getSystemService(NotificationManager.class).createNotificationChannel(ch);
        }
    }

    private String server() {
        return prefs.getString("server", "");
    }

    private static String normalize(String server) {
        String s = server == null ? "" : server.trim();
        while (s.endsWith("/")) s = s.substring(0, s.length() - 1);
        if (!s.isEmpty() && !s.startsWith("http://") && !s.startsWith("https://")) s = "http://" + s;
        if (!s.isEmpty() && !s.matches("^https?://[^/]+:\\d+.*$") && !s.startsWith("https://")) s = s + ":8069";
        return s;
    }

    /** POST a JSON body; returns {"status": code, "body": {...}} or {"status": 0, "error": text}. */
    private String post(String url, String json) {
        JSONObject out = new JSONObject();
        try {
            HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
            c.setConnectTimeout(8000);
            c.setReadTimeout(15000);
            c.setRequestMethod("POST");
            c.setDoOutput(true);
            c.setRequestProperty("Content-Type", "application/json");
            try (OutputStream os = c.getOutputStream()) {
                os.write(json.getBytes(StandardCharsets.UTF_8));
            }
            int code = c.getResponseCode();
            InputStream is = code >= 400 ? c.getErrorStream() : c.getInputStream();
            ByteArrayOutputStream buf = new ByteArrayOutputStream();
            if (is != null) {
                byte[] b = new byte[4096];
                int n;
                while ((n = is.read(b)) > 0) buf.write(b, 0, n);
            }
            out.put("status", code);
            String text = buf.toString("UTF-8");
            try {
                out.put("body", new JSONObject(text));
            } catch (Exception e) {
                out.put("body", new JSONObject());
            }
        } catch (Exception e) {
            try {
                out.put("status", 0);
                out.put("error", String.valueOf(e.getMessage()));
            } catch (Exception ignored) {
            }
        }
        return out.toString();
    }

    class Bridge {
        @JavascriptInterface
        public String saved() {
            JSONObject o = new JSONObject();
            try {
                o.put("server", server());
                o.put("paired", !prefs.getString("token", "").isEmpty());
                o.put("restaurant", prefs.getString("restaurant", ""));
                o.put("device", prefs.getString("device", ""));
            } catch (Exception ignored) {
            }
            return o.toString();
        }

        @JavascriptInterface
        public String pair(String serverText, String code) {
            String srv = normalize(serverText);
            try {
                String res = post(srv + "/gs/waiter/pair", new JSONObject().put("code", code.trim()).toString());
                JSONObject r = new JSONObject(res);
                if (r.optInt("status") == 200) {
                    JSONObject b = r.getJSONObject("body");
                    prefs.edit().putString("server", srv).putString("login", b.getString("login"))
                            .putString("token", b.getString("token")).putString("restaurant", b.optString("restaurant"))
                            .putString("device", b.optString("device")).apply();
                }
                return res;
            } catch (Exception e) {
                return "{\"status\":0,\"error\":\"" + e.getMessage() + "\"}";
            }
        }

        @JavascriptInterface
        public String check() {
            try {
                return post(server() + "/gs/waiter/check", new JSONObject()
                        .put("login", prefs.getString("login", "")).put("token", prefs.getString("token", "")).toString());
            } catch (Exception e) {
                return "{\"status\":0}";
            }
        }

        @JavascriptInterface
        public void open() {
            final String body = "login=" + enc(prefs.getString("login", "")) + "&token=" + enc(prefs.getString("token", ""));
            runOnUiThread(() -> web.postUrl(server() + "/gs/waiter/start", body.getBytes(StandardCharsets.UTF_8)));
        }

        @JavascriptInterface
        public void forget() {
            prefs.edit().remove("login").remove("token").remove("restaurant").remove("device").apply();
            CookieManager.getInstance().removeAllCookies(null);
        }

        @JavascriptInterface
        public void notify(String title, String text) {
            runOnUiThread(() -> {
                vibrate();
                Intent i = new Intent(MainActivity.this, MainActivity.class).setFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP);
                PendingIntent pi = PendingIntent.getActivity(MainActivity.this, 0, i, PendingIntent.FLAG_IMMUTABLE);
                Notification.Builder nb = Build.VERSION.SDK_INT >= 26
                        ? new Notification.Builder(MainActivity.this, CHANNEL) : new Notification.Builder(MainActivity.this);
                nb.setSmallIcon(android.R.drawable.stat_notify_chat).setContentTitle(title).setContentText(text)
                        .setAutoCancel(true).setContentIntent(pi).setPriority(Notification.PRIORITY_HIGH);
                try {
                    getSystemService(NotificationManager.class).notify(notifyId++, nb.build());
                } catch (SecurityException ignored) {
                }
            });
        }

        @JavascriptInterface
        public void vibrate() {
            Vibrator v = (Vibrator) getSystemService(Context.VIBRATOR_SERVICE);
            if (v == null) return;
            if (Build.VERSION.SDK_INT >= 26) v.vibrate(VibrationEffect.createWaveform(new long[]{0, 400, 150, 400}, -1));
            else v.vibrate(new long[]{0, 400, 150, 400}, -1);
        }

        @JavascriptInterface
        public void home() {
            runOnUiThread(() -> web.loadUrl(HOME + "#menu"));
        }
    }

    private static String enc(String s) {
        try {
            return URLEncoder.encode(s, "UTF-8");
        } catch (Exception e) {
            return "";
        }
    }

    @Override
    public void onBackPressed() {
        String url = web != null ? web.getUrl() : null;
        if (url != null && url.contains("/pos/")) {
            web.loadUrl(HOME + "#menu");     // back from the register: the app's own screen, not the browser history
        } else if (web != null && web.canGoBack()) {
            web.goBack();
        } else {
            super.onBackPressed();
        }
    }
}
