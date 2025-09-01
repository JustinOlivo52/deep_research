"""
Research Engine module for Deep Research Streamlit App
"""
import json
import itertools
from openai_client import OpenAIClient

class ResearchEngine:
    """Orchestrates the complete research process"""
    
    def __init__(self, api_key=None):
        """Initialize the research engine"""
        self.client = OpenAIClient(api_key=api_key)
        self.collected_data = []
        self.goal = None
        self.queries = []
    
    def start_research(self, topic):
        """Start the research process with clarifying questions"""
        try:
            questions, clarify_id = self.client.ask_clarifying_questions(topic)
            return questions, clarify_id
        except Exception as e:
            raise Exception(f"Error starting research: {str(e)}")
    
    def process_answers(self, topic, answers, questions, clarify_id):
        """Process user answers and generate research plan"""
        try:
            goals_text, goals_id = self.client.generate_goals_and_queries(
                topic, answers, questions, clarify_id
            )
            
            # Parse the JSON response
            plan = json.loads(goals_text)
            self.goal = plan['goal']
            self.queries = plan['queries']
            
            return self.goal, self.queries, goals_id
        except Exception as e:
            raise Exception(f"Error processing answers: {str(e)}")
    
    def conduct_research(self, max_iterations=3):
        """Conduct the research until goal is met or max iterations reached"""
        try:
            iteration = 0
            while iteration < max_iterations:
                # Run searches for all queries
                for query in self.queries:
                    search_result = self.client.run_web_search(query)
                    self.collected_data.append(search_result)
                
                # Check if we have enough information
                if self.client.evaluate_research(self.collected_data, self.goal):
                    return True, f"Research completed successfully in {iteration + 1} iteration(s)"
                
                # If not enough info, generate more queries
                if iteration < max_iterations - 1:
                    additional_queries_text = self.client.generate_additional_queries(
                        self.collected_data, self.goal, None  # We'll need to track the goals_id
                    )
                    try:
                        new_queries = json.loads(additional_queries_text)
                        self.queries = new_queries.get('queries', [])
                    except json.JSONDecodeError:
                        # If JSON parsing fails, try to extract queries from text
                        self.queries = self._extract_queries_from_text(additional_queries_text)
                
                iteration += 1
            
            return False, f"Research incomplete after {max_iterations} iterations"
            
        except Exception as e:
            raise Exception(f"Error conducting research: {str(e)}")
    
    def generate_report(self):
        """Generate the final research report"""
        try:
            if not self.collected_data or not self.goal:
                raise ValueError("No research data available for report generation")
            
            report = self.client.generate_final_report(self.collected_data, self.goal)
            return report
        except Exception as e:
            raise Exception(f"Error generating report: {str(e)}")
    
    def get_research_summary(self):
        """Get a summary of the research process"""
        return {
            'goal': self.goal,
            'total_searches': len(self.collected_data),
            'queries_used': [item['query'] for item in self.collected_data],
            'data_collected': self.collected_data
        }
    
    def _extract_queries_from_text(self, text):
        """Extract queries from text if JSON parsing fails"""
        lines = text.split('\n')
        queries = []
        for line in lines:
            line = line.strip()
            if line and not line.startswith('{') and not line.startswith('}'):
                # Remove common prefixes and clean up
                line = line.replace('"queries":', '').replace('"', '').strip()
                if line and not line.startswith('[') and not line.startswith(']'):
                    queries.append(line)
        return queries[:5]  # Limit to 5 queries
