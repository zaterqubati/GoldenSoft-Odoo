@echo off
title Golden Soft - Restaurant setup
echo ==================================================
echo   Golden Soft - Restaurant modules for Odoo 20
echo ==================================================

net session >nul 2>&1
if errorlevel 1 (
  echo.
  echo  [!] Please right-click this file and choose "Run as administrator".
  if /i not "%GS_NO_PAUSE%"=="1" pause
  exit /b 1
)

set "ODOO="
for /d %%D in ("C:\Program Files\Odoo 20*") do set "ODOO=%%D"
if not defined ODOO (
  echo  [!] Odoo 20 was not found in C:\Program Files. Install Odoo 20 first.
  if /i not "%GS_NO_PAUSE%"=="1" pause
  exit /b 1
)
echo  Odoo folder: %ODOO%

set "ADDONS=%ODOO%\server\odoo\addons"
for %%M in (gs_access gs_access_pos gs_access_payroll gs_waiter gs_no_upgrade gs_arabic gs_pos_quick_code gs_promotions gs_home gs_license gs_pos_multicurrency gs_accounting gs_pos_printer gs_pos_recipes gs_pos_kds gs_payroll gs_pos_delivery_api gs_pos_reservation gs_restaurant) do (
  echo  Copying %%M ...
  xcopy /E /I /Y /Q "%~dp0addons\%%M" "%ADDONS%\%%M" >nul
  if errorlevel 1 (
    echo  [!] Copy of %%M failed.
    if /i not "%GS_NO_PAUSE%"=="1" pause
    exit /b 1
  )
)
echo  Modules copied.

if /i "%GS_NO_SERVICE%"=="1" goto done
echo  Restarting the Odoo service ...
net stop odoo-server-20.0 >nul 2>&1
net start odoo-server-20.0
echo  Waiting for Odoo to start ...
timeout /t 20 /nobreak >nul
start "" http://localhost:8069

:done
echo.
echo  Done. Continue with the steps in the guide.
if /i not "%GS_NO_PAUSE%"=="1" pause
exit /b 0
