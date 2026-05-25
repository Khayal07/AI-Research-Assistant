"""
Comprehensive Examples - AI Research Assistant

This module demonstrates various usage patterns and real-world scenarios
for the AI Research Assistant multi-agent system.

Examples included:
1. Basic single topic execution
2. Medical domain with safety guardrails
3. Batch processing multiple topics
4. Custom agent orchestration
5. Domain-specific workflows
6. Error handling patterns
7. Integration with file I/O
"""

from ai_research_assistant import (
    Domain,
    ResearchAgent,
    MethodologyAgent,
    SafetyGuardrailAgent,
    ProposalWriterAgent,
    run_ai_research_assistant_system,
)
import datetime
from typing import Dict, List


# ============================================================================
# EXAMPLE 1: Basic Single Topic Execution
# ============================================================================

def example_basic_execution():
    """
    Example 1: Basic single topic execution.
    
    Demonstrates the simplest usage of the system - executing the full
    orchestrator with a single topic.
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 1: Basic Single Topic Execution")
    print("=" * 80)

    topic = "Computer vision for autonomous vehicle perception"

    try:
        proposal = run_ai_research_assistant_system(topic)
        print("\n✓ Proposal generated successfully!")
        print(f"✓ Generated {len(proposal)} characters of markdown")

    except ValueError as e:
        print(f"✗ Input validation failed: {e}")

    except RuntimeError as e:
        print(f"✗ User rejected proposal: {e}")


# ============================================================================
# EXAMPLE 2: Medical Domain with Safety Guardrails
# ============================================================================

def example_medical_domain():
    """
    Example 2: Medical domain detection and automatic safety guardrails.
    
    Demonstrates how the system automatically detects medical domains
    and applies strict safety constraints, disclaimers, and regulatory awareness.
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 2: Medical Domain with Safety Guardrails")
    print("=" * 80)

    medical_topics = [
        "EEG seizure detection using CNN and LSTM",
        "Deep learning for cancer diagnosis from medical imaging",
        "Patient outcome prediction using neural networks",
    ]

    for topic in medical_topics:
        print(f"\n[Processing] Topic: {topic}")

        # Step 1: Research
        research_agent = ResearchAgent()
        metadata = research_agent.execute(topic)
        print(f"  Domain: {metadata.domain.value}")

        # Step 2: Methodology
        methodology_agent = MethodologyAgent()
        methodology = methodology_agent.execute(metadata)
        print(f"  Architecture: {methodology.architecture}")

        # Step 3: Safety Check
        safety_agent = SafetyGuardrailAgent()
        safety = safety_agent.execute(metadata, methodology)
        print(f"  Is Safe: {safety.is_safe}")
        print(f"  Domain Flags: {safety.domain_flags}")
        print(f"  Required Disclaimers: {len(safety.required_disclaimers)}")

        # Step 4: Proposal
        writer_agent = ProposalWriterAgent()
        proposal = writer_agent.execute(metadata, methodology, safety)
        markdown = writer_agent.render_markdown(proposal)
        print(f"  Proposal Length: {len(markdown)} characters")
        print(f"  Has Medical Disclaimers: {len(proposal.disclaimers) > 0}")


# ============================================================================
# EXAMPLE 3: Batch Processing Multiple Topics
# ============================================================================

def example_batch_processing():
    """
    Example 3: Batch processing multiple research topics.
    
    Demonstrates how to process multiple topics programmatically without
    human-in-the-loop approval (by using agents directly instead of orchestrator).
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 3: Batch Processing Multiple Topics")
    print("=" * 80)

    topics = [
        "CNN-based image classification",
        "LSTM for time series forecasting",
        "Transformer for machine translation",
        "Graph neural networks for molecular design",
        "Reinforcement learning for game AI",
    ]

    results = {}

    for topic in topics:
        print(f"\n[Processing {len(results)+1}/{len(topics)}] {topic}")

        try:
            # Execute agents without human approval
            research_agent = ResearchAgent()
            metadata = research_agent.execute(topic)

            methodology_agent = MethodologyAgent()
            methodology = methodology_agent.execute(metadata)

            safety_agent = SafetyGuardrailAgent()
            safety = safety_agent.execute(metadata, methodology)

            writer_agent = ProposalWriterAgent()
            proposal = writer_agent.execute(metadata, methodology, safety)
            markdown = writer_agent.render_markdown(proposal)

            results[topic] = {
                "domain": metadata.domain.value,
                "architecture": methodology.architecture,
                "proposal_length": len(markdown),
                "has_disclaimers": len(proposal.disclaimers) > 0,
            }

            print(f"  ✓ Generated ({metadata.domain.value})")

        except Exception as e:
            results[topic] = {"error": str(e)}
            print(f"  ✗ Failed: {e}")

    # Summary
    print("\n" + "=" * 40)
    print("BATCH PROCESSING SUMMARY")
    print("=" * 40)
    successful = sum(1 for r in results.values() if "error" not in r)
    print(f"Total topics: {len(topics)}")
    print(f"Successful: {successful}")
    print(f"Failed: {len(topics) - successful}")

    for topic, result in results.items():
        if "error" not in result:
            print(f"\n{topic}")
            print(f"  Domain: {result['domain']}")
            print(f"  Architecture: {result['architecture']}")
            print(f"  Length: {result['proposal_length']} chars")


# ============================================================================
# EXAMPLE 4: Custom Agent Orchestration
# ============================================================================

def example_custom_orchestration():
    """
    Example 4: Custom agent orchestration with intermediate processing.
    
    Demonstrates how to build custom workflows using the agents with
    additional processing between stages.
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 4: Custom Agent Orchestration")
    print("=" * 80)

    topic = "Few-shot learning with transformers"

    print(f"\n[Topic] {topic}")

    # Stage 1: Research with analysis
    print("\n[Stage 1] ResearchAgent - Metadata Extraction")
    research_agent = ResearchAgent()
    metadata = research_agent.execute(topic)

    print(f"  Domain: {metadata.domain.value}")
    print(f"  Key Terms: {', '.join(metadata.key_terminology[:3])}...")
    print(f"  Tags: {metadata.domain_tags}")

    # Custom analysis: Term frequency
    print("\n[Custom] Terminology Analysis")
    for term in metadata.key_terminology[:3]:
        freq = metadata.scientific_context.lower().count(term.lower())
        print(f"  '{term}': appears {freq} times")

    # Stage 2: Methodology with evaluation
    print("\n[Stage 2] MethodologyAgent - SOTA Recommendation")
    methodology_agent = MethodologyAgent()
    methodology = methodology_agent.execute(metadata)

    print(f"  Architecture: {methodology.architecture}")
    print(f"  Metrics ({len(methodology.evaluation_metrics)}): {methodology.evaluation_metrics}")
    print(f"  Datasets ({len(methodology.datasets)}): {methodology.datasets}")
    print(f"  Benchmarks ({len(methodology.benchmarks)}): {methodology.benchmarks}")

    # Custom analysis: Metric diversity
    print("\n[Custom] Metric Coverage Analysis")
    metric_categories = {
        "accuracy": ["Accuracy", "Precision", "Recall"],
        "ranking": ["AUC", "NDCG", "MRR"],
        "distance": ["RMSE", "MAE"],
    }
    for category, keywords in metric_categories.items():
        matches = sum(1 for m in methodology.evaluation_metrics if any(k in m for k in keywords))
        print(f"  {category}: {matches} metric(s)")

    # Stage 3: Safety validation
    print("\n[Stage 3] SafetyGuardrailAgent - Compliance Check")
    safety_agent = SafetyGuardrailAgent()
    safety = safety_agent.execute(metadata, methodology)

    print(f"  Is Safe: {safety.is_safe}")
    print(f"  Domain Flags: {len(safety.domain_flags)}")
    print(f"  Disclaimers: {len(safety.required_disclaimers)}")
    print(f"  Recommendations: {len(safety.recommendations)}")

    # Custom analysis: Risk assessment
    if safety.domain_flags:
        print("\n[Custom] Risk Assessment")
        for flag in safety.domain_flags:
            print(f"  ⚠ {flag}")

    # Stage 4: Proposal generation
    print("\n[Stage 4] ProposalWriterAgent - Proposal Synthesis")
    writer_agent = ProposalWriterAgent()
    proposal = writer_agent.execute(metadata, methodology, safety)

    markdown = writer_agent.render_markdown(proposal)
    print(f"  Title: {proposal.title}")
    print(f"  Sections: 7 (Problem, Objective, Methodology, Evaluation, Risks, Steps, Disclaimers)")
    print(f"  Total Length: {len(markdown)} characters")

    # Custom analysis: Section sizes
    print("\n[Custom] Proposal Structure Analysis")
    sections = {
        "Problem Statement": len(proposal.problem_statement),
        "Objective": len(proposal.objective),
        "Methodology": len(proposal.methodology),
        "Evaluation": len(proposal.evaluation),
        "Risks": len(proposal.risks),
        "Next Steps": len(proposal.next_steps),
    }
    for section, length in sections.items():
        print(f"  {section}: {length} chars")


# ============================================================================
# EXAMPLE 5: Domain-Specific Workflows
# ============================================================================

def example_domain_specific_workflows():
    """
    Example 5: Domain-specific workflows optimized for different research areas.
    
    Demonstrates how to customize workflows for specific domains.
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 5: Domain-Specific Workflows")
    print("=" * 80)

    workflows = {
        "Medical": {
            "topic": "AI for early disease detection",
            "focus": ["Safety disclaimers", "Regulatory compliance", "Clinical validation"],
        },
        "Computer Vision": {
            "topic": "Real-time 3D object detection",
            "focus": ["Performance metrics", "Dataset size", "Computational efficiency"],
        },
        "NLP": {
            "topic": "Multilingual text generation with transformers",
            "focus": ["Model size", "Language coverage", "Fine-tuning data"],
        },
    }

    for domain_name, workflow in workflows.items():
        print(f"\n[Domain] {domain_name}")
        print(f"[Topic] {workflow['topic']}")
        print(f"[Focus Areas] {', '.join(workflow['focus'])}")

        try:
            research_agent = ResearchAgent()
            metadata = research_agent.execute(workflow["topic"])

            methodology_agent = MethodologyAgent()
            methodology = methodology_agent.execute(metadata)

            safety_agent = SafetyGuardrailAgent()
            safety = safety_agent.execute(metadata, methodology)

            writer_agent = ProposalWriterAgent()
            proposal = writer_agent.execute(metadata, methodology, safety)

            print(f"[Result] {metadata.domain.value}")
            print(f"  ✓ Generated proposal ({len(writer_agent.render_markdown(proposal))} chars)")

        except Exception as e:
            print(f"[Error] {e}")


# ============================================================================
# EXAMPLE 6: Error Handling Patterns
# ============================================================================

def example_error_handling():
    """
    Example 6: Comprehensive error handling patterns.
    
    Demonstrates proper exception handling for different failure modes.
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 6: Error Handling Patterns")
    print("=" * 80)

    # Test cases with expected errors
    test_cases = [
        ("Valid topic", "CNN for image classification", None),
        ("Empty topic", "", ValueError),
        ("Whitespace topic", "   ", ValueError),
        ("None topic", None, ValueError),
    ]

    for case_name, topic, expected_error in test_cases:
        print(f"\n[Test] {case_name}: '{topic}'")

        try:
            if topic is None:
                raise ValueError("Topic is None")

            research_agent = ResearchAgent()
            metadata = research_agent.execute(topic)
            print(f"  ✓ Success: {metadata.domain.value}")

        except ValueError as e:
            if expected_error == ValueError:
                print(f"  ✓ Caught expected ValueError: {e}")
            else:
                print(f"  ✗ Unexpected ValueError: {e}")

        except Exception as e:
            print(f"  ✗ Unexpected error: {type(e).__name__}: {e}")


# ============================================================================
# EXAMPLE 7: Integration with File I/O
# ============================================================================

def example_file_io_integration():
    """
    Example 7: Integration with file system for proposal persistence.
    
    Demonstrates how to save and manage proposals using file I/O.
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 7: File I/O Integration")
    print("=" * 80)

    topic = "Federated learning for privacy-preserving AI"

    print(f"\n[Topic] {topic}")
    print(f"[Generating proposal...]")

    # Generate proposal
    research_agent = ResearchAgent()
    metadata = research_agent.execute(topic)

    methodology_agent = MethodologyAgent()
    methodology = methodology_agent.execute(metadata)

    safety_agent = SafetyGuardrailAgent()
    safety = safety_agent.execute(metadata, methodology)

    writer_agent = ProposalWriterAgent()
    proposal = writer_agent.execute(metadata, methodology, safety)
    markdown = writer_agent.render_markdown(proposal)

    # Save to file
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"proposal_{timestamp}.md"

    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(markdown)
        print(f"\n✓ Proposal saved to: {filename}")
        print(f"✓ File size: {len(markdown)} bytes")

    except IOError as e:
        print(f"\n✗ Failed to save file: {e}")


# ============================================================================
# EXAMPLE 8: Proposal Analysis & Statistics
# ============================================================================

def example_proposal_analysis():
    """
    Example 8: Analysis and statistics on generated proposals.
    
    Demonstrates how to analyze proposal structure and content.
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 8: Proposal Analysis & Statistics")
    print("=" * 80)

    topics_to_analyze = [
        "CNN for medical image analysis",
        "NLP for sentiment analysis",
        "GNN for drug discovery",
    ]

    analysis_results = []

    for topic in topics_to_analyze:
        print(f"\n[Analyzing] {topic}")

        research_agent = ResearchAgent()
        metadata = research_agent.execute(topic)

        methodology_agent = MethodologyAgent()
        methodology = methodology_agent.execute(metadata)

        safety_agent = SafetyGuardrailAgent()
        safety = safety_agent.execute(metadata, methodology)

        writer_agent = ProposalWriterAgent()
        proposal = writer_agent.execute(metadata, methodology, safety)

        # Analyze
        analysis = {
            "topic": topic,
            "domain": metadata.domain.value,
            "terminology_count": len(metadata.key_terminology),
            "tag_count": len(metadata.domain_tags),
            "architecture": methodology.architecture,
            "metrics_count": len(methodology.evaluation_metrics),
            "dataset_count": len(methodology.datasets),
            "has_medical_flags": len(safety.domain_flags) > 0,
            "disclaimer_count": len(safety.required_disclaimers),
            "recommendation_count": len(safety.recommendations),
        }

        analysis_results.append(analysis)
        print(f"  ✓ Analyzed")

    # Print statistics
    print("\n" + "=" * 40)
    print("ANALYSIS SUMMARY")
    print("=" * 40)

    for result in analysis_results:
        print(f"\n{result['topic']}")
        print(f"  Domain: {result['domain']}")
        print(f"  Terminology: {result['terminology_count']}")
        print(f"  Tags: {result['tag_count']}")
        print(f"  Architecture: {result['architecture']}")
        print(f"  Metrics: {result['metrics_count']}")
        print(f"  Medical Flags: {result['has_medical_flags']}")
        print(f"  Disclaimers: {result['disclaimer_count']}")


# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    """Execute all examples."""
    print("\n" + "=" * 80)
    print("AI RESEARCH ASSISTANT - COMPREHENSIVE EXAMPLES")
    print("=" * 80)

    examples = [
        ("Basic Execution", example_basic_execution),
        ("Medical Domain", example_medical_domain),
        ("Batch Processing", example_batch_processing),
        ("Custom Orchestration", example_custom_orchestration),
        ("Domain-Specific Workflows", example_domain_specific_workflows),
        ("Error Handling", example_error_handling),
        ("File I/O Integration", example_file_io_integration),
        ("Proposal Analysis", example_proposal_analysis),
    ]

    print("\nAvailable Examples:")
    for i, (name, _) in enumerate(examples, 1):
        print(f"  {i}. {name}")

    print("\nTo run all examples, call: main()")
    print("To run specific example, call: example_<name>()")
    print("\nRunning all examples now...\n")

    for name, example_func in examples:
        try:
            example_func()
        except KeyboardInterrupt:
            print(f"\n✗ {name} interrupted by user")
        except Exception as e:
            print(f"\n✗ {name} failed: {e}")

    print("\n" + "=" * 80)
    print("ALL EXAMPLES COMPLETED")
    print("=" * 80)


if __name__ == "__main__":
    main()
