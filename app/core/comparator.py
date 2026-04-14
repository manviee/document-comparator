from app.core.pipeline import generate_text
from app.core import prompts
from app.utils.logger import get_logger

logger = get_logger(__name__)

def compare_documents(a, b):
    logger.info("Starting comparison")

    result = {
        "summary_a": generate_text(prompts.summarize(a)),
        "summary_b": generate_text(prompts.summarize(b)),
        "similarities": generate_text(prompts.similarities(a, b)),
        "differences": generate_text(prompts.differences(a, b)),
        "insights": generate_text(prompts.insights(a, b)),
        "conclusion": generate_text(prompts.conclusion(a, b)),
    }

    logger.info("Comparison complete")
    return result