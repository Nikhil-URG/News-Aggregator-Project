import os
from pathlib import Path
from typing import List, Dict, Optional
import re

# LangChain imports - correct paths for langchain 1.2.8
from langchain_core.documents.base import Document
from langchain_core.prompts.prompt import PromptTemplate

# Try to import LLM providers
ChatOpenAI = None
ChatOllama = None
ChatGoogleGenerativeAI = None
ChatAnthropic = None

try:
    from langchain_openai import ChatOpenAI
except ImportError:
    pass

try:
    from langchain_community.chat_models import ChatOllama
except ImportError:
    pass

try:
    from langchain_google_genai import ChatGoogleGenerativeAI
except ImportError:
    pass

try:
    from langchain_anthropic import ChatAnthropic
except ImportError:
    pass

# Secure configuration loading
try:
    from dotenv import load_dotenv
    env_path = Path(__file__).parent / '.env'
    load_dotenv(dotenv_path=env_path)
except ImportError:
    pass


def get_api_key(service: str) -> Optional[str]:
    """Retrieve API key from environment variables."""
    key_mapping = {
        'openai': 'OPENAI_API_KEY',
        'anthropic': 'ANTHROPIC_API_KEY',
        'google': 'GOOGLE_API_KEY'
    }
    env_var = key_mapping.get(service, f'{service.upper()}_API_KEY')
    return os.getenv(env_var)


def find_latest_descriptions_file() -> Optional[str]:
    """Find the most recent descriptions file."""
    import glob
    files = glob.glob("descriptions_*.txt")
    if files:
        return sorted(files)[-1]
    return None


class ArticleSummarizer:
    """Summarize multiple articles with a single comprehensive summary."""
    
    def __init__(self, model_provider: str = "google", model_name: str = None, temperature: float = 0.3):
        """
        Initialize the summarizer.
        
        Args:
            model_provider: 'openai', 'anthropic', 'ollama', or 'google'
            model_name: Specific model name
            temperature: 0.0-1.0
        """
        self.model_provider = model_provider.lower()
        self.model_name = model_name
        self.temperature = temperature
        self.llm = self._initialize_llm()
        
    def _initialize_llm(self):
        """Initialize the language model."""
        model_name = self.model_name
        
        if self.model_provider == "openai":
            api_key = get_api_key('openai')
            if not api_key:
                raise ValueError("OPENAI_API_KEY not found in .env file")
            model = model_name or "gpt-3.5-turbo"
            return ChatOpenAI(model_name=model, temperature=self.temperature, api_key=api_key)
            
        elif self.model_provider == "anthropic":
            api_key = get_api_key('anthropic')
            if not api_key:
                raise ValueError("ANTHROPIC_API_KEY not found in .env file")
            model = model_name or "claude-3-haiku-20240307"
            return ChatAnthropic(model=model, temperature=self.temperature, api_key=api_key)
            
        elif self.model_provider == "ollama":
            if ChatOllama is None:
                raise ImportError("langchain-community not installed. Run: pip install langchain-community")
            model = model_name or "llama3.2"
            return ChatOllama(model=model, temperature=self.temperature, base_url="http://localhost:11434")
            
        elif self.model_provider == "google":
            api_key = get_api_key('google')
            if not api_key:
                raise ValueError("GOOGLE_API_KEY not found in .env file")
            # Use a valid Google model
            model = model_name or "gemini-1.5-flash"
            return ChatGoogleGenerativeAI(model=model, temperature=self.temperature, google_api_key=api_key)
            
        else:
            raise ValueError(f"Unsupported provider: {self.model_provider}. Use: openai, anthropic, ollama, google")
    
    def load_descriptions(self, file_path: str) -> str:
        """
        Load all descriptions from a file and combine them.
        
        Args:
            file_path: Path to descriptions text file
            
        Returns:
            Combined text of all descriptions
        """
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Split by double newlines
        descriptions = [d.strip() for d in content.split('\n\n') if d.strip()]
        
        print(f"[OK] Loaded {len(descriptions)} descriptions from {path.name}")
        
        # Combine all descriptions
        combined = f"=== NEWS ARTICLES (Total: {len(descriptions)}) ===\n\n"
        for i, desc in enumerate(descriptions, 1):
            combined += f"[Article {i}]\n{desc}\n\n"
        
        return combined
    
    def generate_single_summary(self, combined_text: str, max_words: int = 300) -> str:
        """
        Generate ONE comprehensive summary for all articles.
        
        Args:
            combined_text: All article descriptions combined
            max_words: Maximum words in summary
            
        Returns:
            Single comprehensive summary
        """
        prompt_template = """You are a professional news analyst. Read through all the news articles below and create ONE comprehensive summary.

ARTICLES:
{text}

INSTRUCTIONS:
1. Read all articles carefully
2. Identify the main topic and key points
3. Create ONE unified summary that captures the essence of all articles
4. Highlight any common themes or important developments
5. Keep the summary to approximately {max_words} words
6. Use neutral, factual tone

COMPREHENSIVE SUMMARY:"""
        
        prompt = PromptTemplate(
            template=prompt_template,
            input_variables=["text", "max_words"]
        )
        
        chain = prompt | self.llm
        
        try:
            result = chain.invoke({
                "text": combined_text,
                "max_words": max_words
            })
            return result.content.strip()
        except Exception as e:
            raise RuntimeError(f"Failed to generate summary: {e}")
    
    def save_summary(self, summary: str, output_path: str = "comprehensive_summary.txt"):
        """Save the summary to a file."""
        output = Path(output_path)
        timestamp = "=" * 60
        
        with open(output, 'w', encoding='utf-8') as f:
            f.write(f"{timestamp}\n")
            f.write("NEWS COMPREHENSIVE SUMMARY\n")
            f.write(f"{timestamp}\n\n")
            f.write(summary)
            f.write(f"\n\n{timestamp}\n")
        
        print(f"[OK] Summary saved to: {output}")


def main():
    """Main execution."""
    
    # Find the descriptions file
    descriptions_file = find_latest_descriptions_file()
    if not descriptions_file:
        print("[Error] No descriptions_*.txt file found.")
        print("       Run News_fetcher.py first to fetch news.")
        return
    
    print("=" * 60)
    print("ARTICLE SUMMARIZER")
    print("=" * 60)
    
    # Configuration
    provider = os.getenv('LLM_PROVIDER', 'google')
    model = os.getenv('LLM_MODEL', None)
    
    print(f"[Info] Using provider: {provider}")
    
    try:
        # Initialize summarizer
        summarizer = ArticleSummarizer(
            model_provider=provider,
            model_name=model,
            temperature=0.3
        )
        
        # Load descriptions
        combined_text = summarizer.load_descriptions(descriptions_file)
        
        # Generate single comprehensive summary
        print("\n[Processing] Generating comprehensive summary...")
        summary = summarizer.generate_single_summary(combined_text, max_words=300)
        
        # Display summary
        print("\n" + "=" * 60)
        print("COMPREHENSIVE SUMMARY")
        print("=" * 60)
        print(summary)
        print("=" * 60)
        
        # Save summary
        output_file = descriptions_file.replace("descriptions_", "summary_").replace(".txt", ".txt")
        summarizer.save_summary(summary, output_file)
        
        print("\n[OK] Done!")
        
    except FileNotFoundError as e:
        print(f"[Error] {e}")
    except ValueError as e:
        print(f"[Error] Configuration: {e}")
        print("       Set LLM_PROVIDER in .env file (openai, anthropic, ollama, google)")
    except ImportError as e:
        print(f"[Error] Missing package: {e}")
    except RuntimeError as e:
        print(f"[Error] LLM Error: {e}")
        print("       Check your API key and model configuration.")
    except Exception as e:
        print(f"[Error] Unexpected error: {e}")


if __name__ == "__main__":
    main()
