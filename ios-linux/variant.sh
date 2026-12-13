# Varianten för bygget i WSL (kopierat från mobilfabriken/ios-linux, 2026-12-13). Quillmoor Cases har bara en variant.
#   . ios-linux/variant.sh [quillmoor]     sätter VARIANT APPNAMN BUNDLE APPID NAMN SCHEMA
# APPNAMN = SwiftPM-produkten (körbara filen, modulen, ~/xt/<APPNAMN>, ~/xt/ut/<APPNAMN>.ipa).
# APPID = appens Apple ID i App Store Connect.
VARIANT=${1:-quillmoor}
case "$VARIANT" in
  quillmoor) APPNAMN=QuillmoorCases; BUNDLE=io.eightbitcat.quillmoor; APPID=6846835917; NAMN="Quillmoor Cases"; SCHEMA=quillmoor ;;
  *) echo "okänd variant «$VARIANT» (quillmoor)" >&2; return 1 2>/dev/null || exit 1 ;;
esac
export VARIANT APPNAMN BUNDLE APPID NAMN SCHEMA
