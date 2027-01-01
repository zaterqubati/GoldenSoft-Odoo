import win32print
P = env["pos.printer"]
try:
    own = win32print.GetDefaultPrinter()
except Exception as e:
    own = "none: %s" % e
print("SYSOWN", ascii(own))
print("SYSDEFAULT", ascii(P.gs_windows_default_name()))
print("SYSLIST", ascii(P.gs_windows_printers()))
