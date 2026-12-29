#!/usr/bin/env bash
# Jetson Orin Nano: otonom arac yazilim kurulumu (JetPack 7.2.x, Ubuntu 24.04).
# Calistirma:  bash ~/otonomclaude/kod/jetson/kurulum.sh
# Ayni betigi ikinci kez calistirmak zararsizdir: kurulu olani atlar.
# Ekrana yazilanlarin hepsi ~/kurulum_kaydi.txt dosyasina da kaydedilir.

set -u
KAYIT="$HOME/kurulum_kaydi.txt"
exec > >(tee -a "$KAYIT") 2>&1

ADIM=0
HATA=0
adim() { ADIM=$((ADIM + 1)); echo; echo "=== ADIM $ADIM: $1 ==="; }
tamam() { echo "  TAMAM: $1"; }
uyari() { echo "  UYARI: $1"; }
hata() { echo "  HATA: $1"; HATA=$((HATA + 1)); }
APT="sudo apt-get -y -o DPkg::Lock::Timeout=900"

echo "Kurulum basladi: $(date)"

adim "On kontrol"
if [ "$(id -u)" -eq 0 ]; then
    echo "  HATA: Bu betigi sudo ile degil, normal kullanici olarak calistir:  bash kurulum.sh"
    exit 1
fi
if [ "$(uname -m)" != "aarch64" ]; then
    echo "  HATA: Bu betik yalniz Jetson'da (aarch64) calisir. Bu makine: $(uname -m)"
    exit 1
fi
tamam "Kullanici: $USER, ev klasoru: $HOME"
if [ "$(date +%Y)" -lt 2025 ]; then
    uyari "Saat yanlis gorunuyor ($(date)). Internet baglantisi acikken saat birkac dakikada kendiliginden duzelir; duzelmezse sag ustten saat ayarini kontrol et."
fi
if ! sudo -v; then
    echo "  HATA: sudo sifresi kabul edilmedi."
    exit 1
fi
tamam "sudo sifresi alindi"

adim "Internet kontrolu"
if getent hosts github.com >/dev/null 2>&1 && getent hosts ports.ubuntu.com >/dev/null 2>&1; then
    tamam "Internet var"
else
    echo "  HATA: Internet yok. Wi-Fi'ye ya da Ethernet'e baglan, sonra betigi yeniden calistir."
    exit 1
fi

adim "Paket listesini guncelle ve sistemi yukselt (7.2.1 -> 7.2.x)"
echo "  Not: Arka planda otomatik guncelleme calisiyorsa betik bitmesini bekler (en fazla 15 dk)."
if $APT update; then tamam "Paket listesi guncel"; else hata "apt update basarisiz"; fi
if sudo DEBIAN_FRONTEND=noninteractive apt-get -y -o DPkg::Lock::Timeout=900 \
       -o Dpkg::Options::=--force-confdef -o Dpkg::Options::=--force-confold dist-upgrade; then
    tamam "Sistem yukseltildi"
else
    hata "dist-upgrade basarisiz. Sunu calistirip betigi tekrar calistir:  sudo dpkg --configure -a"
fi

adim "Gerekli paketler"
PAKETLER="python3-serial python3-numpy v4l-utils git pipx"
if python3 -c "import cv2" 2>/dev/null; then
    tamam "OpenCV zaten kurulu ($(python3 -c 'import cv2; print(cv2.__version__)')), python3-opencv atlandi"
else
    PAKETLER="$PAKETLER python3-opencv"
fi
if $APT install $PAKETLER; then tamam "Kuruldu: $PAKETLER"; else hata "Paket kurulumu basarisiz: $PAKETLER"; fi

adim "Python kutuphanelerini dene"
if python3 -c "import cv2, serial, numpy; print('  OpenCV', cv2.__version__, '| NumPy', numpy.__version__, '| pyserial', serial.__version__)"; then
    tamam "cv2, serial, numpy calisiyor"
else
    hata "Python kutuphanelerinden biri acilmadi (yukaridaki hata satirina bak)"
fi

adim "USB (Pico) ve kamera izni"
if sudo usermod -aG dialout,video "$USER"; then tamam "$USER: dialout ve video gruplarina eklendi (yeniden baslatinca gecerli)"; else hata "usermod basarisiz"; fi

adim "ModemManager'i kapat (Pico'ya karismasin)"
if systemctl list-unit-files ModemManager.service 2>/dev/null | grep -q ModemManager; then
    sudo systemctl disable --now ModemManager.service && tamam "ModemManager kapatildi" || hata "ModemManager kapatilamadi"
else
    tamam "ModemManager kurulu degil, gerek yok"
fi

adim "Kodlari indir ya da guncelle"
DEPO="$HOME/otonomclaude"
if [ -d "$DEPO/.git" ]; then
    if git -C "$DEPO" pull --ff-only; then tamam "Kodlar guncellendi: $DEPO"
    else uyari "git pull yapilamadi (kodda yerel degisiklik olabilir). Kodlar oldugu gibi birakildi."; fi
elif [ -e "$DEPO" ]; then
    hata "$DEPO var ama git deposu degil. Klasorun adini degistir:  mv ~/otonomclaude ~/otonomclaude_eski  sonra betigi tekrar calistir."
else
    if git clone https://github.com/gencbeyinlernet/otonomclaude.git "$DEPO"; then tamam "Kodlar indirildi: $DEPO"; else hata "git clone basarisiz"; fi
fi

adim "mpremote (Pico'yu Jetson'dan guncelleme araci)"
export PATH="$HOME/.local/bin:$PATH"
if command -v mpremote >/dev/null 2>&1; then
    tamam "mpremote zaten kurulu"
elif pipx install mpremote; then
    tamam "mpremote kuruldu"
else
    hata "pipx install mpremote basarisiz"
fi
pipx ensurepath >/dev/null 2>&1 && tamam "~/.local/bin PATH'e eklendi (yeni terminalde gecerli)"

adim "Guc modu"
MOD=$(sudo /usr/sbin/nvpmodel -q 2>/dev/null | grep -i "NV Power Mode" | head -1)
echo "  Su anki mod: ${MOD:-okunamadi}"
if echo "$MOD" | grep -q "MAXN_SUPER"; then
    tamam "MAXN SUPER acik"
else
    uyari "MAXN SUPER degil. Sag ustteki NVIDIA simgesi -> Power Mode -> MAXN SUPER sec; yeniden baslatma isterse kabul et."
fi

adim "Kamera kontrolu"
if v4l2-ctl --list-devices 2>/dev/null | grep -q "/dev/video"; then
    v4l2-ctl --list-devices 2>/dev/null | sed 's/^/  /'
    tamam "Kamera goruldu"
else
    uyari "Kamera gorulmedi. Kamera takili degilse sorun yok; takiliysa baska USB girisine tak."
fi

echo
echo "=============================================="
if [ "$HATA" -eq 0 ]; then
    echo " KURULUM BITTI, HATA YOK."
    echo " Simdi yeniden baslat:  sudo reboot"
else
    echo " KURULUM BITTI, $HATA HATA VAR."
    echo " Yukaridaki HATA satirlarini oku. Kayit dosyasi: $KAYIT"
    echo " Duzeltip betigi tekrar calistirabilirsin; kurulu olanlari atlar."
fi
echo "=============================================="
