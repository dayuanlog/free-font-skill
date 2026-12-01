"""Prepare one indexed font weight and its original license from local resources or GitHub."""
import argparse
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import urllib.error
import urllib.parse
import urllib.request
from font_catalog import ROOT, cache_dir, find_font, safe_filename, validate_font


def resource_path(relative):
    path = PurePosixPath(relative)
    if path.is_absolute() or ".." in path.parts or "\\" in relative or not path.parts or path.parts[0] != "font-resources":
        raise ValueError("资源路径无效。")
    resolved = (ROOT.parent / Path(*path.parts)).resolve()
    if ROOT.parent.resolve() not in resolved.parents:
        raise ValueError("资源路径超出项目。")
    return resolved


def resource_url(data, relative):
    resource_path(relative)
    base = os.environ.get("FONT_MIRROR") or data["resource_base_url"]
    parsed = urllib.parse.urlsplit(base)
    if parsed.scheme != "https" and not (parsed.scheme == "http" and parsed.hostname in ("localhost", "127.0.0.1", "::1")):
        raise ValueError("FONT_MIRROR 应使用 HTTPS；本机测试可使用回环 HTTP。")
    if parsed.query or parsed.fragment:
        raise ValueError("FONT_MIRROR 应为仓库根地址，不含查询或片段。")
    return base.rstrip("/") + "/" + urllib.parse.quote(relative, safe="/")


def download(data, relative, target, expected, validator=None):
    temporary = target.with_name(target.name + ".part")
    try:
        request = urllib.request.Request(resource_url(data, relative), headers={"User-Agent": "free-font-skill/0.10"})
        with urllib.request.urlopen(request, timeout=30) as response, temporary.open("wb") as output:
            total = 0
            while True:
                chunk = response.read(128 * 1024)
                if not chunk:
                    break
                total += len(chunk)
                if total > expected:
                    raise ValueError("下载文件超过登记大小。")
                output.write(chunk)
        if temporary.stat().st_size != expected:
            raise ValueError("下载文件大小与登记版本不同。")
        if validator:
            validator(temporary)
        os.replace(temporary, target)
    finally:
        temporary.unlink(missing_ok=True)


def licenses(data, font, cache, offline):
    paths = []
    directory = cache / "licenses"
    directory.mkdir(exist_ok=True)
    for item in font["license"]["resources"]:
        source = resource_path(item["path"])
        target = directory / (font["family_id"] + "-" + source.name)
        if target.is_file():
            if target.stat().st_size != item["bytes"]:
                raise ValueError("缓存许可大小不同，请另选 FONT_CACHE 目录。")
        elif source.is_file():
            if source.stat().st_size != item["bytes"]:
                raise ValueError("本地许可大小与索引不同。")
            temporary = target.with_name(target.name + ".part")
            try:
                shutil.copyfile(source, temporary)
                os.replace(temporary, target)
            finally:
                temporary.unlink(missing_ok=True)
        elif offline:
            raise ValueError("字体可用，但离线缓存中缺少随附许可。")
        else:
            download(data, item["path"], target, item["bytes"])
        paths.append(str(target.resolve()))
    return paths


def manual(font, reason):
    return {"status": "official_page", "id": font["id"], "name": font["name"],
            "homepage": font.get("homepage"), "reason": reason, "document": font["document"]}


def fetch(identifier, local_file=None, offline=False, weight=None):
    data, font = find_font(identifier, weight)
    if font["status"] != "indexed" or not font.get("filename"):
        return manual(font, "尚未登记本款实际文件，请使用原发布入口。")
    cache = cache_dir()
    cache.mkdir(parents=True, exist_ok=True)
    target = cache / safe_filename(font["filename"])
    source = None
    origin = "cache"
    try:
        if target.exists():
            try:
                validate_font(target, font)
            except ValueError as error:
                raise ValueError("缓存中存在同名不同版本文件，请另选 FONT_CACHE；原文件已保留。") from error
        else:
            if local_file:
                source = Path(local_file).expanduser().resolve()
                origin = "provided-file"
            elif resource_path(font["resource_path"]).is_file():
                source = resource_path(font["resource_path"])
                origin = "local-repository"
            elif offline:
                return {"status": "unavailable_offline", "id": font["id"], "reason": "本地资源与独立缓存中没有此字体；可提供已有文件。"}
            elif font["download"]["kind"] != "repository":
                return manual(font, "本条尚未提供仓库资源，请使用登记的原发布入口。")
            else:
                origin = "mirror" if os.environ.get("FONT_MIRROR") else "github"
                download(data, font["resource_path"], target, font["font_bytes"], lambda path: validate_font(path, font))
            if source is not None:
                validate_font(source, font)
                temporary = target.with_name(target.name + ".part")
                try:
                    shutil.copyfile(source, temporary)
                    validate_font(temporary, font)
                    os.replace(temporary, target)
                finally:
                    temporary.unlink(missing_ok=True)
        license_files = licenses(data, font, cache, offline)
    except urllib.error.HTTPError as error:
        return manual(font, "仓库资源或随附许可暂不可用（HTTP " + str(error.code) + "）。请检查该文件是否已同步到仓库；当前可从原发布入口获取。")
    return {"status": "ready", "id": font["id"], "family_id": font["family_id"], "name": font["name"],
            "path": str(target.resolve()), "weight": font["weight"], "style": font["style"],
            "version": font["version"], "source": origin, "license_files": license_files,
            "document": font["document"], "license_type": font["license"]["type"],
            "license_summary": font["license"]["summary"],
            "variation_settings": {axis['tag']:(font['weight'] if axis['tag']=='wght' else axis['default']) for axis in font.get('variable_axes',[])}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id", help="字体系列 ID 或具体字重 ID")
    parser.add_argument("--weight", help="字重数值或样式名；系列默认使用预览所用字重")
    parser.add_argument("--local-file")
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--open-official", action="store_true")
    args = parser.parse_args()
    try:
        result = fetch(args.id, args.local_file, args.offline, args.weight)
    except (ValueError, OSError) as error:
        result = {"status": "error", "reason": str(error)}
    if args.open_official and result.get("status") == "official_page" and result.get("homepage"):
        import webbrowser
        webbrowser.open(result["homepage"])
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif result["status"] == "ready":
        print(result["path"])
    else:
        print(result.get("reason", "字体尚不可用。"))
        if result.get("homepage"):
            print(result["homepage"])
    return 0 if result["status"] == "ready" else 2


if __name__ == "__main__":
    raise SystemExit(main())
