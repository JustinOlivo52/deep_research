"""
OpenAI Client module for Deep Research Streamlit App
"""
from openai import OpenAI
from config import OPENAI_API_KEY, MODEL, MODEL_MINI, TOOLS, DEVELOPER_MESSAGE

class OpenAIClient:
    """Handles OpenAI API interactions"""
    
    def __init__(self, api_key=None):
        """Initialize OpenAI client"""
        # Use provided API key or fall back to environment variable
        if api_key:
            self.api_key = api_key
        elif OPENAI_API_KEY:
            self.api_key = OPENAI_API_KEY
        else:
            raise ValueError("OpenAI API key not provided and not found in environment variables")
        
        self.client = OpenAI(api_key=self.api_key)
    
    def ask_clarifying_questions(self, topic):
        """Ask 5 clarifying questions about the research topic"""
        prompt_to_clarify = f"""
        Ask 5 numbered questions about the following topic: {topic}.
        The goal of the questions is to clarify the topic.
        Reply only with the questions.
        """
        
        clarify = self.client.responses.create(
            model=MODEL_MINI,
            input=prompt_to_clarify,
            instructions=DEVELOPER_MESSAGE
        )
        
        questions = clarify.output[0].content[0].text.split('\n')
        return questions, clarify.id
    
    def generate_goals_and_queries(self, topic, answers, questions, previous_response_id):
        """Generate research goals and web search queries"""
        prompt_goals = f"""
        Using the user answers {answers} to the questions {questions}, write a goal sentence and 5 web search queries for the research about {topic}
        Output: A json list of the goal and the 5 web search queries that will reach it.
        Format: {{"goal": "...", "queries": ["q1", ....]}}
        """
        
        goal_and_queries = self.client.responses.create(
            model=MODEL,
            input=prompt_goals,
            previous_response_id=previous_response_id,
            instructions=DEVELOPER_MESSAGE
        )
        
        return goal_and_queries.output[0].content[0].text, goal_and_queries.id
    
    def run_web_search(self, query):
        """Perform a web search for a given query"""
        web_search = self.client.responses.create(
            model=MODEL,
            input=f"search: {query}",
            instructions=DEVELOPER_MESSAGE,
            tools=TOOLS
        )
        
        return {
            'query': query,
            'resp_id': web_search.output[1].id,
            'research_output': web_search.output[1].content[0].text
        }
    
    def evaluate_research(self, collected_data, goal):
        """Evaluate if collected research satisfies the goal"""
        review = self.client.responses.create(
            model=MODEL,
            input=[
                {"role": "developer", "content": f"Research goal: {goal}"},
                {"role": "assistant", "content": str(collected_data)},
                {"role": "user", "content": "Does this information willfully satisfy the goal? Answer Yes or No only."}
            ],
            instructions=DEVELOPER_MESSAGE
        )
        
        return "yes" in review.output[0].content[0].text.lower()
    
    def generate_additional_queries(self, collected_data, goal, previous_response_id):
        """Generate additional search queries if goal not met"""
        more_searches = self.client.responses.create(
            model=MODEL,
            input=[
                {"role": "assistant", "content": f"Current data: {str(collected_data)}"},
                {"role": "user", "content": f"This has not met the goal: {goal}. Write 5 other web searches to achieve the goal"}
            ],
            instructions=DEVELOPER_MESSAGE,
            previous_response_id=previous_response_id
        )
        
        return more_searches.output[0].content[0].text
    
    def generate_final_report(self, collected_data, goal):
        """Generate the final research report"""
        report = self.client.responses.create(
            model=MODEL,
            input=[
                {"role": "developer", "content": (
                    f"Write a complete and detailed report about research goal: {goal}"
                    "Cite Sources inline using [n] and append a reference"
                    "list mapping [n] to url"
                )},
                {"role": "assistant", "content": str(collected_data)}
            ],
            instructions=DEVELOPER_MESSAGE
        )
        
        return report.output[0].content[0].text
