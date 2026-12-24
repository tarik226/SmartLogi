import httpx

from app.core.config import settings


class GroqUnavailableError(Exception):
    pass


class GroqClient:

    def generate_response(self, messages: list[dict]) -> str:

        headers = {
            "Authorization": f"Bearer {settings.GROQ_API_KEY}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": settings.GROQ_MODEL,
            "messages": messages,
            "temperature": 0.3,
            "max_completion_tokens": 800
        }

        try:
            response = httpx.post(
                settings.GROQ_BASE_URL,
                headers=headers,
                json=payload,
                timeout=settings.GROQ_TIMEOUT
            )

            response.raise_for_status()

            result = response.json()

            answer = result["choices"][0]["message"]["content"]

            if not answer:
                raise GroqUnavailableError(
                    "The AI returned an empty response"
                )

            return answer

        except httpx.TimeoutException as exc:
            raise GroqUnavailableError(
                "The AI service timed out"
            ) from exc

        except httpx.HTTPStatusError as exc:
            raise GroqUnavailableError(
                f"Groq API returned HTTP {exc.response.status_code}"
            ) from exc

        except (httpx.RequestError, KeyError, IndexError, ValueError) as exc:
            raise GroqUnavailableError(
                "Unable to communicate with the AI service"
            ) from exc