# Build and publish a legal video without git push access (tested 2 Jan 2027)

Scheduled sessions often have no add_repo tool and cannot push. This route needs only Composio.

1. Write scripts.py, scenes.py and posts.json in the session. Check them there first (voice length, stills).
2. Commit those text files to `legal/<folder>/` with GITHUB_COMMIT_MULTIPLE_FILES (account github_doto-holily, branch main).
3. In COMPOSIO_REMOTE_WORKBENCH, start the build detached (a cell is limited to 180 s):

```python
import subprocess, requests, time, os, base64
SRC = "legal/<folder>"; WD = "/home/user/legal_" + SRC.replace("/", "_")
r, e = run_composio_tool("GITHUB_GET_RAW_REPOSITORY_CONTENT", {"owner": "amarent7-sys", "repo": "reels", "path": "tools/workbench_build.py", "ref": "main"}, account="github_doto-holily")
open("/home/user/workbench_build.py", "w").write(requests.get(r["data"]["content"]["s3url"]).text)
subprocess.Popen(f"nohup python3 /home/user/workbench_build.py {SRC} x > /home/user/wb.log 2>&1 &", shell=True, start_new_session=True)
```
   For the weekly, add a third argument: `{SRC} x weekly`.
4. Poll `WD/status.txt` in further cells (sleep up to 160 s each) until DONE or FAILED. A daily Short takes about 5 minutes. On FAILED read /home/user/wb.log, fix, rerun.
5. `r, e = upload_local_file(WD + "/out.mp4")` gives `s3key` and `s3_url` (full quality). Do the same for cover.jpg.
   - Instagram: video_url = s3_url, cover_url = the cover's s3_url.
   - LinkedIn: LINKEDIN_UPLOAD_VIDEO with file {name, mimetype: "video/mp4", s3key}.
   - YouTube: videoFile {name, mimetype: "video/mp4", s3key}.
6. Commit `small.mp4` as `videos/legal/<folder>/part-1.mp4` and cover.jpg as `legal/<folder>/cover.jpg` (base64, GITHUB_COMMIT_MULTIPLE_FILES, one file per call; a request may not exceed 4.7 MB).
