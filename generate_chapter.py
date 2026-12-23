Run python generate_chapter.py
Traceback (most recent call last):
Model gemini-3.8-flash attempt 1 timed out / network error: The read operation timed out
  File "/home/runner/work/Telugu-stories/Telugu-stories/generate_chapter.py", line 121, in <module>
    raise last_error or RuntimeError("All Gemini models failed to respond.")
  File "/home/runner/work/Telugu-stories/Telugu-stories/generate_chapter.py", line 90, in <module>
    with request.urlopen(req, timeout=request_timeout) as resp:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/urllib/request.py", line 215, in urlopen
Retrying gemini-3.8-flash in 2s...
Model gemini-3.8-flash attempt 2 timed out / network error: The read operation timed out
Retrying gemini-3.8-flash in 4s...
Model gemini-3.8-flash attempt 3 timed out / network error: The read operation timed out
Model gemini-4-hydrogen attempt 1 failed with HTTP 503: {
  "error": {
    "code": 503,
    "message": "This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.",
    "status": "UNAVAILABLE"
  }
}

Retrying gemini-4-hydrogen in 2s...
Model gemini-4-hydrogen attempt 2 failed with HTTP 503: {
  "error": {
    "code": 503,
    "message": "This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.",
    "status": "UNAVAILABLE"
  }
}

Retrying gemini-4-hydrogen in 4s...
Model gemini-4-hydrogen attempt 3 failed with HTTP 503: {
  "error": {
    "code": 503,
    "message": "This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.",
    "status": "UNAVAILABLE"
  }
}

Model gemini-flash-latest attempt 1 timed out / network error: The read operation timed out
Retrying gemini-flash-latest in 2s...
Model gemini-flash-latest attempt 2 failed with HTTP 503: {
  "error": {
    "code": 503,
    "message": "This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.",
    "status": "UNAVAILABLE"
  }
}

Retrying gemini-flash-latest in 4s...
Model gemini-flash-latest attempt 3 failed with HTTP 503: {
  "error": {
    "code": 503,
    "message": "This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.",
    "status": "UNAVAILABLE"
  }
}

    return opener.open(url, data, timeout)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/urllib/request.py", line 521, in open
    response = meth(req, response)
               ^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/urllib/request.py", line 630, in http_response
    response = self.parent.error(
               ^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/urllib/request.py", line 559, in error
    return self._call_chain(*args)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/urllib/request.py", line 492, in _call_chain
    result = func(*args)
             ^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/urllib/request.py", line 639, in http_error_default
    raise HTTPError(req.full_url, code, msg, hdrs, fp)
urllib.error.HTTPError: HTTP Error 503: Service Unavailable
Error: Process completed with exit code 1.
0s
0s
