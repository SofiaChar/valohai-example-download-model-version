# Valohai Model Version File Downloader

This simple Python script downloads all files that belong to a specific **model version** in [Valohai](https://valohai.com).  


## Requirements

- Python **3.8+**


## Usage

1. Save the script as **`api_download_model.py`**.
2. Run it from the command line:

```bash
python api_download_model.py  --model-id 0190308c-a131-ae13-fade-bb4dcb3f5dd2   --counter 2   --out ./model_version_files   --token YOUR_VALOHAI_API_TOKEN
```

Or set your token as an environment variable:

```bash
export VALOHAI_API_TOKEN=YOUR_VALOHAI_API_TOKEN
python api_download_model.py --model-id 0190308c-a131-ae13-fade-bb4dcb3f5dd2 --counter 2   --out ./model_version_files
```


## Arguments

| Argument | Description | Default |
|-----------|--------------|----------|
| `--model-id` | The Valohai **model ID** to query. | *(required)* |
| `--counter` | Model version counter number. | `2` |
| `--out` | Destination folder for downloaded files. | `./model_version_files` |
| `--token` | Valohai API token (optional if `VALOHAI_API_TOKEN` env var is set). | — |


The script will:

1. Fetch all model versions for the given model ID  
2. Find the one with `counter == 2`  
3. Retrieve its dataset version  
4. Download all files to `./model_version_files`


## Notes

- To easily find your model ID, open the model in the Valohai web UI and copy it directly from the URL.
Example:
https://app.valohai.com/p/<organization>/<project_name>/models/<model-id>/
- The script preserves any folder structure that exists in the dataset.  
- Works for all Valohai environments (same API endpoint).  
- If no files are found, check that the model version has an associated dataset version.
