"""Stdlib client for any OpenAI-compatible endpoint (Ollama, llama.cpp, vLLM, hosted)."""
import json
import time
import urllib.error
import urllib.request

from . import __version__

SYSTEM = ("Answer accurately in the language of the question. Do not invent sources or facts. "
          "State material uncertainty explicitly.")


class ProviderError(RuntimeError):
    pass


def chat(config, model, prompt, retries=3):
    payload = {"model": model, "temperature": config.temperature, "max_tokens": config.max_tokens,
               "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt}]}
    headers = {"Content-Type": "application/json", "User-Agent": f"ZSDRs/{__version__}"}
    if config.api_key:
        headers["Authorization"] = f"Bearer {config.api_key}"
    request = urllib.request.Request(config.base_url + "/chat/completions",
                                     json.dumps(payload).encode(), headers, method="POST")
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(request, timeout=config.timeout) as response:
                content = json.load(response)["choices"][0]["message"]["content"]
            if not isinstance(content, str) or not content.strip():
                raise ProviderError("empty response")
            return content.strip()
        except urllib.error.HTTPError as exc:
            error = f"HTTP {exc.code}: {exc.read().decode(errors='replace')[:500]}"
            if exc.code < 500 and exc.code != 429:
                raise ProviderError(error) from exc
        except (OSError, ValueError, KeyError, IndexError, TypeError) as exc:
            error = str(exc)
        if attempt < retries - 1:
            time.sleep(1.5 * 2 ** attempt)
    raise ProviderError(f"failed after {retries} attempts: {error}")
