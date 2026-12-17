"""YouTube title / description / tags templates (generic, configurable)."""
from . import config


def make_title(topic, hours=None):
    topic = topic.strip().title()
    if hours:
        return f"{hours} Hours {topic} | Deep Sleep & Relaxation"
    return f"{topic} | You Won't Believe What Happens Next!"


def make_description(topic, channel_name=None):
    channel = channel_name or config.get("CHANNEL_ONE_NAME", "My Channel")
    return (
        f"Welcome to {channel}.\n\n"
        f"{topic.strip().capitalize()} - made to help you relax, focus and sleep deeply.\n\n"
        "If this helped you, please subscribe and turn on the bell.\n\n"
        "Disclaimer: This video is for relaxation purposes only and is not "
        "a substitute for medical advice.\n\n"
        "#sleep #relaxation #calm"
    )


def make_tags(topic):
    words = [w for w in topic.lower().split() if len(w) > 2]
    base = ["sleep music", "relaxing sounds", "deep sleep", "calm", "meditation"]
    return ", ".join(dict.fromkeys(words + base))


def youtube_pack(topic, hours=None):
    return {
        "title": make_title(topic, hours),
        "description": make_description(topic),
        "tags": make_tags(topic),
    }
