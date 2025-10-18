"""
Test script for Abby agent
Run this to verify the agent is working correctly.
"""

from abby.agent import root_agent
from google.adk.runner.session_runner import SessionRunner

def test_abby():
    """Test Abby agent with sample queries."""
    
    print("🌟 Testing Abby - Access Finder Agent 🌟")
    print("=" * 60)
    
    # Create a session runner
    runner = SessionRunner(agent=root_agent)
    
    # Test queries
    test_queries = [
        "What cities do you cover?",
        "Find accessible clinics in Nairobi",
        "Show me employment services",
        "Find wheelchair accessible transport in Mombasa"
    ]
    
    for query in test_queries:
        print(f"\n👤 Query: {query}")
        print("-" * 60)
        
        # Run the agent
        result = runner.run(query)
        
        print(f"🤖 Abby: {result.content}")
        print()

if __name__ == "__main__":
    test_abby()
