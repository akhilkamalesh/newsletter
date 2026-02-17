import os
import google.generativeai as genai
from typing import List
from dotenv import load_dotenv
from article import Article

class NewsSummarizerAgent:

    def __init__(self):        
        load_dotenv()
        self.api_key = os.getenv("GEMINI_API_KEY")
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash') # Fast & cost-effective for summaries

    def _generate_prompt(self, title:str, content:str):
        """
        Creating the agent prompt that will be used in the summarizer
        """
        return f"""
            You are an expert news editor. Your role is to summarize the following article's content into exactly 4 concise bullet points.
            Focus on the "who, what, where, and why." 
            
            Rules:
            - Use a professional yet engaging tone.
            - Each bullet point must be a single sentence.
            - Do not include introductory text like "Here is the summary."

            Return the bullet points in an array format, without any additional text or formatting.

            Article Title: {title}
            Article Content: {content}
        """
    
    def summarize(self, article: Article):
        prompt = self._generate_prompt(article.title, article.content)
        response = self.model.generate_content(prompt)
        print(response)

        article.summary = response

    def process_all(self, articles: List[Article]):
        """Process a list of articles sequentially."""
        for art in articles:
            print(f"Summarizing: {art.title}...")
            self.summarize(art)