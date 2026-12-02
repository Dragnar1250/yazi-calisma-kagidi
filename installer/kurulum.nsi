; Yazı Çalışma Kâğıdı — kurulum (kullanıcıya özel, yönetici izni gerekmez)
Unicode true
!ifndef VERSION
  !define VERSION "1.1.0"
!endif
!define APPNAME "Yazı Çalışma Kâğıdı"
!define APPID "YaziCalismaKagidi"
!define EXE "YaziCalismaKagidi.exe"
!define UNKEY "Software\Microsoft\Windows\CurrentVersion\Uninstall\${APPID}"

Name "${APPNAME}"
OutFile "out\YaziCalismaKagidi-Kurulum-${VERSION}.exe"
InstallDir "$LOCALAPPDATA\Programs\${APPID}"
InstallDirRegKey HKCU "${UNKEY}" "InstallLocation"
RequestExecutionLevel user
SetCompressor zlib
BrandingText "${APPNAME} ${VERSION}"

VIProductVersion "${VERSION}.0"
VIAddVersionKey /LANG=1055 "ProductName" "${APPNAME}"
VIAddVersionKey /LANG=1055 "CompanyName" "Efe Ergün"
VIAddVersionKey /LANG=1055 "FileDescription" "${APPNAME} kurulumu"
VIAddVersionKey /LANG=1055 "FileVersion" "${VERSION}"
VIAddVersionKey /LANG=1055 "ProductVersion" "${VERSION}"
VIAddVersionKey /LANG=1055 "LegalCopyright" "Harfler: MEB TemelYazi (HBY Tasarım)"

!include "MUI2.nsh"
!define MUI_ICON "icon.ico"
!define MUI_UNICON "icon.ico"
!define MUI_ABORTWARNING
!define MUI_WELCOMEPAGE_TITLE "${APPNAME} kurulumuna hoş geldin"
!define MUI_WELCOMEPAGE_TEXT "Bu sihirbaz ${APPNAME} ${VERSION} sürümünü bilgisayarına kuracak.$\r$\n$\r$\nKurulum yalnız senin Windows kullanıcına yapılır, yönetici izni gerekmez. Masaüstüne ve Başlat menüsüne kısayol eklenir; güncellemeler uygulamanın içinden otomatik gelir.$\r$\n$\r$\nDevam etmek için İleri'ye bas."
!define MUI_FINISHPAGE_RUN "$INSTDIR\${EXE}"
!define MUI_FINISHPAGE_RUN_TEXT "${APPNAME} uygulamasını şimdi aç"

!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "Turkish"

Section "Kur"
  SetOutPath "$INSTDIR"
  File "files\${EXE}"
  File "files\resources.neu"
  File "files\icon.ico"
  File "files\OKUBENI.txt"
  SetOutPath "$INSTDIR\Yazi tipleri"
  File "files\TemelYazi-Kesik.ttf"
  File "files\TemelYazi-Noktali.ttf"
  File "files\TemelYazi-Kontur.ttf"
  SetOutPath "$INSTDIR"
  WriteUninstaller "$INSTDIR\Kaldir.exe"

  CreateShortCut "$DESKTOP\${APPNAME}.lnk" "$INSTDIR\${EXE}" "" "$INSTDIR\icon.ico" 0
  CreateDirectory "$SMPROGRAMS\${APPNAME}"
  CreateShortCut "$SMPROGRAMS\${APPNAME}\${APPNAME}.lnk" "$INSTDIR\${EXE}" "" "$INSTDIR\icon.ico" 0
  CreateShortCut "$SMPROGRAMS\${APPNAME}\Yazı tipleri klasörü.lnk" "$INSTDIR\Yazi tipleri"
  CreateShortCut "$SMPROGRAMS\${APPNAME}\${APPNAME} kaldır.lnk" "$INSTDIR\Kaldir.exe"

  WriteRegStr HKCU "${UNKEY}" "DisplayName" "${APPNAME}"
  WriteRegStr HKCU "${UNKEY}" "DisplayVersion" "${VERSION}"
  WriteRegStr HKCU "${UNKEY}" "DisplayIcon" "$INSTDIR\icon.ico"
  WriteRegStr HKCU "${UNKEY}" "Publisher" "Efe Ergün"
  WriteRegStr HKCU "${UNKEY}" "InstallLocation" "$INSTDIR"
  WriteRegStr HKCU "${UNKEY}" "UninstallString" '"$INSTDIR\Kaldir.exe"'
  WriteRegStr HKCU "${UNKEY}" "URLInfoAbout" "https://github.com/Dragnar1250/yazi-calisma-kagidi"
  WriteRegDWORD HKCU "${UNKEY}" "NoModify" 1
  WriteRegDWORD HKCU "${UNKEY}" "NoRepair" 1
  WriteRegDWORD HKCU "${UNKEY}" "EstimatedSize" 4200
SectionEnd

Section "Uninstall"
  Delete "$DESKTOP\${APPNAME}.lnk"
  RMDir /r "$SMPROGRAMS\${APPNAME}"
  Delete "$INSTDIR\${EXE}"
  Delete "$INSTDIR\YaziCalismaKagidi.eski.exe"
  Delete "$INSTDIR\resources.neu"
  Delete "$INSTDIR\icon.ico"
  Delete "$INSTDIR\OKUBENI.txt"
  RMDir /r "$INSTDIR\Yazi tipleri"
  RMDir /r "$INSTDIR\.tmp"
  RMDir /r "$INSTDIR\.storage"
  Delete "$INSTDIR\Kaldir.exe"
  RMDir "$INSTDIR"
  DeleteRegKey HKCU "${UNKEY}"
SectionEnd
