#!/usr/bin/env python3
import os
import argparse
import requests

API_ROOT = "https://app.valohai.com/api/v0"

def headers(token: str) -> dict:
    return {"Authorization": f"Token {token}"}

def get_model_version_by_counter(model_id: str, counter: int, token: str) -> dict:
    url = f"{API_ROOT}/model-versions/"
    r = requests.get(url, headers=headers(token), params={"model": model_id})
    r.raise_for_status()
    data = r.json()
    items = data["results"] if isinstance(data, dict) and "results" in data else [data]
    for mv in items:
        if mv.get("counter") == counter:
            return mv
    available = [mv.get("counter") for mv in items]
    raise SystemExit(f"Model version with counter={counter} not found. Available: {available}")

def download_dataset_version(dataset_version_url: str, dest_dir: str, token: str) -> None:
    r = requests.get(dataset_version_url, headers=headers(token))
    r.raise_for_status()
    details = r.json()
    files = details.get("files", [])
    if not files:
        print("No files found in this dataset version.")
        return

    os.makedirs(dest_dir, exist_ok=True)
    print(f"Downloading {len(files)} files to: {os.path.abspath(dest_dir)}")

    for f in files:
        datum = f.get("datum", {})
        datum_id = datum["id"]
        rel_path = datum.get("path") or datum.get("name") or datum_id
        out_path = os.path.join(dest_dir, rel_path)
        os.makedirs(os.path.dirname(out_path), exist_ok=True)

        # get presigned URL then stream to disk
        presign = requests.get(f"{API_ROOT}/data/{datum_id}/download/", headers=headers(token))
        presign.raise_for_status()
        url = presign.json()["url"]

        with requests.get(url, stream=True) as dr:
            dr.raise_for_status()
            with open(out_path, "wb") as fh:
                for chunk in dr.iter_content(chunk_size=1024 * 1024):
                    if chunk:
                        fh.write(chunk)
        print(f"✓ {rel_path}")

def main():
    parser = argparse.ArgumentParser(description="Download files for a Valohai model version (by counter).")
    parser.add_argument("--token", help="Valohai API token (or set VALOHAI_API_TOKEN).")
    parser.add_argument("--model-id", required=True, help="Valohai model ID (e.g. 0190...5dd2).")
    parser.add_argument("--counter", type=int, default=2, help="Model version counter (default: 2).")
    parser.add_argument("--out", default="./model_version_files", help="Destination directory.")
    args = parser.parse_args()

    token = args.token or os.environ.get("VALOHAI_API_TOKEN")
    if not token:
        raise SystemExit("Provide --token or set VALOHAI_API_TOKEN.")

    mv = get_model_version_by_counter(args.model_id, args.counter, token)
    dataset_version_url = mv["dataset_version"]["url"].rstrip("/") + "/"
    download_dataset_version(dataset_version_url, args.out, token)

if __name__ == "__main__":
    main()
