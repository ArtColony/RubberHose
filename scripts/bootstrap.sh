#!/usr/bin/env bash
set -euo pipefail
case "$(uname -sm)" in
  "Darwin arm64") target=aarch64-apple-darwin ;;
  "Linux x86_64") target=x86_64-unknown-linux ;;
  *) echo "Install PSCat 0.8.0 and psanim 0.4.0 in .tools/bin manually" >&2; exit 1 ;;
esac
mkdir -p .tools/bin
cd .tools
while read -r digest archive; do
  [[ $archive == *"$target"* ]] || continue
  name=${archive%%-*}
  version=${archive#*-}
  version=${version%%-*}
  if [[ ! -f $archive ]]; then
    curl -fLsS --retry 3 "https://github.com/PSCatLabs/$name/releases/download/v$version/$archive" -o "$archive.part"
    mv "$archive.part" "$archive"
  fi
  echo "$digest  $archive" | shasum -a 256 -c -
  tar -xzf "$archive" "${archive%.tar.gz}/$name"
  ln -sfn "../${archive%.tar.gz}/$name" "bin/$name"
  test "$(bin/$name --version)" = "$name $version"
  "bin/$name" --version
done < ../scripts/engines.sha256
# Newsprint prints the Sunday page (scripts/sunday.sh). It is fetched at one commit, never copied into this repository. It draws our
# characters from its own .tools/rubberhose, which here is a link to these very files. Never run its own bootstrap: that undoes the link.
np=$(cat ../scripts/newsprint.rev)
if [[ ! -d newsprint/.git || $(git -C newsprint rev-parse HEAD 2>/dev/null) != "$np" ]]; then
  [[ -d newsprint/.git ]] || git init -q newsprint
  git -C newsprint sparse-checkout set lib scripts fonts
  git -C newsprint fetch -q --depth 1 --filter=blob:none https://github.com/ArtColony/newsprint.git "$np"
  git -C newsprint -c advice.detachedHead=false checkout -q FETCH_HEAD
fi
git -C newsprint diff --quiet HEAD || { echo "Files are missing or changed in .tools/newsprint. Move that folder away and run this again" >&2; exit 1; }
mkdir -p newsprint/.tools && ln -sfn ../../.. newsprint/.tools/rubberhose
echo "Newsprint ${np:0:7}"
