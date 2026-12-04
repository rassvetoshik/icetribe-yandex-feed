set -eu
mkdir -p docs
if ! node scripts/build-feed.mjs; then
  for feed in yandex-direct.yml catalog-pages.yml; do
    curl -fsSL --retry 3 "https://rassvetoshik.github.io/icetribe-yandex-feed/$feed" -o "docs/$feed"
    python3 -c 'import sys,xml.etree.ElementTree as ET; assert ET.parse(sys.argv[1]).find("./shop/offers/offer") is not None' "docs/$feed"
  done
fi
source_feed=$(mktemp)
trap 'rm -f "$source_feed"' EXIT
curl -fsSL --retry 3 https://icetribe.ru/feed/yandex.yml -o "$source_feed"
python3 build-ad-feed.py "$source_feed" ICETRIBE-feed-copy-all.json docs/icetribe-ads.yml
