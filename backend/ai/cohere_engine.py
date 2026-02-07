import cohere
from config import COHERE_API_KEY
import httpx

co = cohere.Client(COHERE_API_KEY)

def career_mentor(prompt):
    try:
        response = co.chat(
            model="command-a-03-2025",
            message=prompt,
            temperature=0.4
        )

        # Primary output for command-a models
        if hasattr(response, "text") and response.text:
            return response.text.strip()

        # Fallback for other chat formats
        try:
            for block in response.message.content:
                if block.get("type") == "text":
                    return block.get("text")
        except Exception:
            pass

        return "AI response was generated but could not be read properly."

    except (httpx.ConnectError, httpx.RequestError) as e:
        print("⚠️ Network error while calling Cohere:", e)
        return (
            "We could not connect to the AI service due to a network issue. "
            "This does not mean you are behind. Please check your internet "
            "connection and try again."
        )

    except Exception as e:
        print("⚠️ Unexpected AI error:", e)
        return (
            "AI guidance could not be generated at the moment. "
            "Please try again after some time."
        )
