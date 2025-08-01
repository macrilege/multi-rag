#!/usr/bin/env python3
"""
Multi-company API key test script for RAG system.

Usage:
    python scripts/test_multi_company.py
    python scripts/test_multi_company.py --config scripts/test_companies.json
"""

import argparse
import json
import sys
import asyncio
import aiohttp
from pathlib import Path
from typing import Dict, List, Any


# Default test configuration
DEFAULT_TEST_CONFIG = {
    "api_url": "http://localhost:8000",
    "companies": [
        {
            "name": "Example Company",
            "rag_id": "example_company",
            "api_key": "dev-key-change-in-production",
            "test_queries": [
                "What is our return policy?",
                "Tell me about customer support",
                "What are your business hours?"
            ]
        },
        {
            "name": "Company ABC",
            "rag_id": "company_abc",
            "api_key": "abc-company-key-123",
            "test_queries": [
                "What products do we offer?",
                "How do I make a warranty claim?",
                "What is our shipping policy?"
            ]
        },
        {
            "name": "Company XYZ",
            "rag_id": "company_xyz", 
            "api_key": "xyz-company-key-456",
            "test_queries": [
                "What are our core values?",
                "How do I contact technical support?",
                "What training programs are available?"
            ]
        }
    ]
}


class MultiCompanyTester:
    """Test RAG system with multiple companies and API keys."""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.api_url = config["api_url"]
        self.companies = config["companies"]
        self.results = []
    
    async def test_health_check(self) -> bool:
        """Test if the RAG API is accessible."""
        print("🏥 Testing API health...")
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(f"{self.api_url}/health") as response:
                    if response.status == 200:
                        data = await response.json()
                        print(f"   ✅ API is healthy (Status: {data['status']})")
                        print(f"   📊 Ollama available: {data['ollama_available']}")
                        print(f"   🤖 Models loaded: {len(data['models_loaded'])}")
                        return True
                    else:
                        print(f"   ❌ API health check failed: {response.status}")
                        return False
        except Exception as e:
            print(f"   ❌ Connection failed: {e}")
            return False
    
    async def test_company_rag_ids(self) -> List[str]:
        """Get available RAG IDs from the API."""
        print("\n📋 Loading available RAG IDs...")
        
        try:
            # Use the first company's API key for this test
            api_key = self.companies[0]["api_key"]
            headers = {"X-API-Key": api_key}
            
            async with aiohttp.ClientSession() as session:
                async with session.get(f"{self.api_url}/rag-ids", headers=headers) as response:
                    if response.status == 200:
                        data = await response.json()
                        rag_ids = data["rag_ids"]
                        print(f"   ✅ Found {len(rag_ids)} RAG IDs: {', '.join(rag_ids)}")
                        return rag_ids
                    else:
                        print(f"   ❌ Failed to load RAG IDs: {response.status}")
                        return []
        except Exception as e:
            print(f"   ❌ Error loading RAG IDs: {e}")
            return []
    
    async def test_company_chat(self, company: Dict[str, Any]) -> Dict[str, Any]:
        """Test chat functionality for a specific company."""
        company_name = company["name"]
        rag_id = company["rag_id"]
        api_key = company["api_key"]
        
        print(f"\n🏢 Testing {company_name} (RAG ID: {rag_id})")
        print(f"   🔑 Using API key: {api_key[:10]}...")
        
        company_results = {
            "company": company_name,
            "rag_id": rag_id,
            "api_key_works": False,
            "queries_tested": 0,
            "successful_queries": 0,
            "failed_queries": 0,
            "query_results": []
        }
        
        headers = {
            "Content-Type": "application/json",
            "X-API-Key": api_key
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                for i, query in enumerate(company["test_queries"], 1):
                    print(f"   💬 Query {i}: {query}")
                    
                    payload = {
                        "rag_id": rag_id,
                        "query": query,
                        "max_chunks": 3,
                        "temperature": 0.2
                    }
                    
                    try:
                        async with session.post(
                            f"{self.api_url}/chat",
                            headers=headers,
                            json=payload
                        ) as response:
                            
                            company_results["queries_tested"] += 1
                            
                            if response.status == 200:
                                data = await response.json()
                                print(f"      ✅ Success! Response length: {len(data['response'])} chars")
                                print(f"      📚 Sources used: {len(data.get('sources', []))}")
                                
                                company_results["successful_queries"] += 1
                                company_results["api_key_works"] = True
                                company_results["query_results"].append({
                                    "query": query,
                                    "success": True,
                                    "response_length": len(data['response']),
                                    "sources_count": len(data.get('sources', []))
                                })
                                
                                # Show first 100 chars of response
                                preview = data['response'][:100] + "..." if len(data['response']) > 100 else data['response']
                                print(f"      💭 Preview: {preview}")
                                
                            else:
                                error_text = await response.text()
                                print(f"      ❌ Failed: {response.status} - {error_text}")
                                company_results["failed_queries"] += 1
                                company_results["query_results"].append({
                                    "query": query,
                                    "success": False,
                                    "error": f"{response.status}: {error_text}"
                                })
                    
                    except Exception as e:
                        print(f"      ❌ Query failed: {e}")
                        company_results["failed_queries"] += 1
                        company_results["query_results"].append({
                            "query": query,
                            "success": False,
                            "error": str(e)
                        })
                    
                    # Small delay between queries
                    await asyncio.sleep(0.5)
        
        except Exception as e:
            print(f"   ❌ Company test failed: {e}")
        
        return company_results
    
    async def run_all_tests(self):
        """Run comprehensive tests for all companies."""
        print("🚀 Starting Multi-Company RAG API Tests")
        print("=" * 60)
        
        # Health check
        api_healthy = await self.test_health_check()
        if not api_healthy:
            print("\n❌ API is not healthy. Cannot proceed with tests.")
            return
        
        # Load available RAG IDs
        available_rag_ids = await self.test_company_rag_ids()
        
        # Test each company
        for company in self.companies:
            result = await self.test_company_chat(company)
            self.results.append(result)
        
        # Print summary
        self.print_summary(available_rag_ids)
    
    def print_summary(self, available_rag_ids: List[str]):
        """Print test results summary."""
        print("\n" + "=" * 60)
        print("📊 TEST RESULTS SUMMARY")
        print("=" * 60)
        
        total_companies = len(self.results)
        working_companies = sum(1 for r in self.results if r["api_key_works"])
        total_queries = sum(r["queries_tested"] for r in self.results)
        successful_queries = sum(r["successful_queries"] for r in self.results)
        
        print(f"🏢 Companies tested: {total_companies}")
        print(f"✅ Companies with working API keys: {working_companies}")
        print(f"💬 Total queries tested: {total_queries}")
        print(f"🎯 Successful queries: {successful_queries}")
        print(f"📋 Available RAG IDs: {len(available_rag_ids)}")
        
        print("\n📈 Per-Company Results:")
        for result in self.results:
            status = "✅ WORKING" if result["api_key_works"] else "❌ FAILED"
            success_rate = (result["successful_queries"] / result["queries_tested"] * 100) if result["queries_tested"] > 0 else 0
            print(f"   {result['company']} ({result['rag_id']}): {status} - {success_rate:.1f}% success rate")
        
        # Check for missing RAG IDs
        tested_rag_ids = {r["rag_id"] for r in self.results}
        missing_rag_ids = set(available_rag_ids) - tested_rag_ids
        if missing_rag_ids:
            print(f"\n⚠️  RAG IDs available but not tested: {', '.join(missing_rag_ids)}")
        
        # Check for non-existent RAG IDs
        non_existent = tested_rag_ids - set(available_rag_ids)
        if non_existent:
            print(f"\n❌ RAG IDs in config but not available: {', '.join(non_existent)}")


def load_config(config_path: str) -> Dict[str, Any]:
    """Load test configuration from file or use default."""
    if config_path and Path(config_path).exists():
        with open(config_path, 'r') as f:
            return json.load(f)
    else:
        return DEFAULT_TEST_CONFIG


def save_default_config(output_path: str):
    """Save default configuration to file."""
    with open(output_path, 'w') as f:
        json.dump(DEFAULT_TEST_CONFIG, f, indent=2)
    print(f"💾 Default configuration saved to {output_path}")


async def main():
    parser = argparse.ArgumentParser(description="Test multi-company RAG API with different keys")
    parser.add_argument("--config", help="Path to test configuration JSON file")
    parser.add_argument("--save-config", help="Save default config to specified path and exit")
    parser.add_argument("--api-url", default="http://localhost:8000", 
                       help="API base URL (default: http://localhost:8000)")
    
    args = parser.parse_args()
    
    if args.save_config:
        save_default_config(args.save_config)
        return
    
    # Load configuration
    config = load_config(args.config)
    
    # Override API URL if provided
    if args.api_url != "http://localhost:8000":
        config["api_url"] = args.api_url
    
    # Create and run tester
    tester = MultiCompanyTester(config)
    await tester.run_all_tests()


if __name__ == "__main__":
    asyncio.run(main())
