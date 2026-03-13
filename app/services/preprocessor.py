import re
import demoji

def clean_nlp_text(text: str) -> str:
    """
    Removes hashtags, emojis, and common chat-emoticons (xd, :), etc.)
    Source: Regular Expressions for NLP (Python re documentation)
    """
    # Remove Emojis
    text = demoji.replace(text, "")
    
    # Remove Hashtags and Mentions
    text = re.sub(r'#\w+|@\w+', '', text)
    
    # Remove Common Chat Emoticons and "xd" style tokens
    # Patterns for :), :(, :D, ;), xd, XD
    emoticon_pattern = r'(?::|;|=)(?:-)?(?:\)|\(|D|P)|[xX][dD]+'
    text = re.sub(emoticon_pattern, '', text)
    
    # Clean extra whitespace
    text = " ".join(text.split())
    
    return text.lower()