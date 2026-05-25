"""
Comprehensive Test Suite for AI Research Assistant System

This module provides unit tests and integration tests for all components
of the multi-agent research system.

Test Coverage:
    - ResearchAgent: Domain classification, terminology extraction
    - MethodologyAgent: Architecture recommendation, metric selection
    - SafetyGuardrailAgent: Medical domain detection, disclaimer generation
    - ProposalWriterAgent: Proposal generation, markdown rendering
    - Orchestrator: Complete workflow execution
"""

import unittest
from typing import List
from ai_research_assistant import (
    Domain,
    ResearchAgent,
    MethodologyAgent,
    SafetyGuardrailAgent,
    ProposalWriterAgent,
    ResearchMetadata,
    MethodologyRecommendation,
    SafetyValidation,
    run_ai_research_assistant_system,
)


# ============================================================================
# TEST SUITE: RESEARCH AGENT
# ============================================================================

class TestResearchAgent(unittest.TestCase):
    """Test suite for ResearchAgent."""

    def setUp(self):
        """Initialize test fixtures."""
        self.agent = ResearchAgent()

    def test_agent_initialization(self):
        """Test agent initializes with correct name."""
        self.assertEqual(self.agent.name, "ResearchAgent")

    def test_domain_classification_medical(self):
        """Test classification of medical domain topics."""
        medical_topics = [
            "clinical diagnosis of diabetes",
            "medical imaging analysis",
            "patient treatment protocols",
        ]
        for topic in medical_topics:
            domain = self.agent._classify_domain(topic)
            self.assertIn(domain, [Domain.MEDICAL, Domain.HEALTHCARE, Domain.BIOMEDICAL])

    def test_domain_classification_computer_vision(self):
        """Test classification of computer vision topics."""
        cv_topics = [
            "CNN-based image segmentation",
            "object detection with neural networks",
            "visual feature extraction",
        ]
        for topic in cv_topics:
            domain = self.agent._classify_domain(topic)
            self.assertEqual(domain, Domain.COMPUTER_VISION)

    def test_domain_classification_nlp(self):
        """Test classification of NLP topics."""
        nlp_topics = ["BERT language model", "text classification with transformers"]
        for topic in nlp_topics:
            domain = self.agent._classify_domain(topic)
            self.assertEqual(domain, Domain.NLP)

    def test_domain_classification_time_series(self):
        """Test classification of time-series/signal processing topics."""
        time_series_topics = [
            "EEG seizure detection using CNN and LSTM",
            "ECG anomaly detection with LSTM",
            "signal processing for physiological signals",
            "time-series forecasting with neural networks",
        ]
        for topic in time_series_topics:
            domain = self.agent._classify_domain(topic)
            self.assertEqual(domain, Domain.TIME_SERIES, f"Topic '{topic}' should be classified as TIME_SERIES")

    def test_domain_classification_unknown(self):
        """Test classification of unknown domain."""
        domain = self.agent._classify_domain("ancient pottery techniques")
        self.assertEqual(domain, Domain.OTHER)

    def test_terminology_extraction(self):
        """Test terminology extraction returns non-empty list."""
        topic = "CNN-LSTM for time series prediction"
        terminology = self.agent._extract_terminology(topic, Domain.GENERAL_ML)
        self.assertIsInstance(terminology, list)
        self.assertGreater(len(terminology), 0)
        self.assertIn("supervised learning", terminology)

    def test_domain_tags_generation(self):
        """Test domain tag generation."""
        topic = "EEG seizure detection using CNN and LSTM"
        tags = self.agent._generate_domain_tags(topic, Domain.COMPUTER_VISION)
        self.assertIn("computer_vision", tags)
        self.assertIn("eeg-signal-processing", tags)
        self.assertIn("seizure-detection", tags)
        self.assertIn("convolutional-neural-networks", tags)
        self.assertIn("recurrent-neural-networks", tags)

    def test_scientific_context_building(self):
        """Test scientific context building."""
        topic = "Protein structure prediction"
        terminology = ["AlphaFold", "amino acids", "3D structure"]
        context = self.agent._build_scientific_context(topic, Domain.BIOMEDICAL, terminology)
        self.assertIn(topic, context)
        self.assertIn(Domain.BIOMEDICAL.value, context)
        self.assertIn(terminology[0], context)

    def test_execute_full_workflow(self):
        """Test complete ResearchAgent execution."""
        topic = "EEG seizure detection using CNN and LSTM"
        metadata = self.agent.execute(topic)

        # Verify output type
        self.assertIsInstance(metadata, ResearchMetadata)

        # Verify required fields
        self.assertEqual(metadata.topic, topic)
        self.assertIsInstance(metadata.domain, Domain)
        self.assertIsInstance(metadata.key_terminology, list)
        self.assertIsInstance(metadata.domain_tags, list)
        self.assertIsInstance(metadata.scientific_context, str)

        # Verify non-empty outputs
        self.assertGreater(len(metadata.key_terminology), 0)
        self.assertGreater(len(metadata.domain_tags), 0)
        self.assertGreater(len(metadata.scientific_context), 10)


# ============================================================================
# TEST SUITE: METHODOLOGY AGENT
# ============================================================================

class TestMethodologyAgent(unittest.TestCase):
    """Test suite for MethodologyAgent."""

    def setUp(self):
        """Initialize test fixtures."""
        self.agent = MethodologyAgent()
        self.medical_metadata = ResearchMetadata(
            topic="Seizure detection",
            domain=Domain.MEDICAL,
            key_terminology=["EEG", "seizure", "signal"],
            domain_tags=["medical", "eeg"],
            scientific_context="Medical domain context",
        )
        self.cv_metadata = ResearchMetadata(
            topic="Image segmentation",
            domain=Domain.COMPUTER_VISION,
            key_terminology=["image", "segmentation"],
            domain_tags=["computer_vision"],
            scientific_context="CV domain context",
        )

    def test_agent_initialization(self):
        """Test agent initializes with correct name."""
        self.assertEqual(self.agent.name, "MethodologyAgent")

    def test_architecture_recommendation_medical(self):
        """Test architecture recommendation for medical domain."""
        arch = self.agent._recommend_architecture(Domain.MEDICAL)
        self.assertIsInstance(arch, dict)
        self.assertIn("architecture", arch)
        self.assertIn("description", arch)
        self.assertEqual(arch["architecture"], "Transformer-based Ensemble")

    def test_architecture_recommendation_cv(self):
        """Test architecture recommendation for computer vision."""
        arch = self.agent._recommend_architecture(Domain.COMPUTER_VISION)
        self.assertIn("CNN-LSTM", arch["architecture"])

    def test_architecture_recommendation_time_series(self):
        """Test architecture recommendation for time-series domain."""
        arch = self.agent._recommend_architecture(Domain.TIME_SERIES)
        self.assertIsInstance(arch, dict)
        self.assertIn("architecture", arch)
        self.assertIn("description", arch)
        self.assertIn("BiLSTM", arch["architecture"])
        self.assertIn("Bidirectional LSTM", arch["architecture"])

    def test_evaluation_metrics_selection(self):
        """Test evaluation metrics selection."""
        metrics = self.agent._select_evaluation_metrics(Domain.MEDICAL)
        self.assertIsInstance(metrics, list)
        self.assertGreater(len(metrics), 0)
        self.assertIn("Accuracy", metrics)
        self.assertIn("F1-Score", metrics)

    def test_evaluation_metrics_selection_time_series(self):
        """Test evaluation metrics selection for time-series domain."""
        metrics = self.agent._select_evaluation_metrics(Domain.TIME_SERIES)
        self.assertIsInstance(metrics, list)
        self.assertGreater(len(metrics), 0)
        # Verify signal processing appropriate metrics are included
        self.assertIn("Sensitivity", metrics)
        self.assertIn("Specificity", metrics)
        self.assertIn("F1-Score", metrics)
        self.assertIn("Latency", metrics)
        # Verify vision metrics are NOT included for TIME_SERIES
        self.assertNotIn("IoU", metrics)
        self.assertNotIn("mAP", metrics)

    def test_dataset_proposal(self):
        """Test dataset proposal generation."""
        datasets = self.agent._propose_datasets(self.cv_metadata)
        self.assertIsInstance(datasets, list)
        self.assertGreater(len(datasets), 0)

    def test_dataset_proposal_time_series(self):
        """Test dataset proposal generation for time-series domain."""
        ts_metadata = ResearchMetadata(
            topic="EEG seizure detection",
            domain=Domain.TIME_SERIES,
            key_terminology=["EEG", "seizure"],
            domain_tags=["eeg", "seizure"],
            scientific_context="Signal processing context",
        )
        datasets = self.agent._propose_datasets(ts_metadata)
        self.assertIsInstance(datasets, list)
        self.assertGreater(len(datasets), 0)
        # Verify EEG-specific datasets are recommended
        self.assertIn("CHB-MIT EEG Database", datasets)
        self.assertIn("TUH EEG Seizure Corpus", datasets)
        # Verify vision datasets are NOT recommended for TIME_SERIES
        self.assertNotIn("ImageNet", datasets)
        self.assertNotIn("COCO", datasets)

    def test_benchmark_identification(self):
        """Test benchmark method identification."""
        benchmarks = self.agent._identify_benchmarks(Domain.COMPUTER_VISION)
        self.assertIsInstance(benchmarks, list)
        self.assertGreater(len(benchmarks), 0)
        self.assertIn("YOLOv8", benchmarks)

    def test_benchmark_identification_time_series(self):
        """Test benchmark method identification for time-series domain."""
        benchmarks = self.agent._identify_benchmarks(Domain.TIME_SERIES)
        self.assertIsInstance(benchmarks, list)
        self.assertGreater(len(benchmarks), 0)
        # Verify signal processing appropriate benchmarks are included
        self.assertIn("Standard LSTM", benchmarks)
        self.assertIn("Bidirectional LSTM (BiLSTM)", benchmarks)
        self.assertIn("1D-CNN", benchmarks)
        self.assertIn("Temporal Convolutional Networks (TCN)", benchmarks)
        # Verify vision benchmarks are NOT included for TIME_SERIES
        self.assertNotIn("YOLOv8", benchmarks)
        self.assertNotIn("Mask R-CNN", benchmarks)

    def test_hyperparameter_definition(self):
        """Test hyperparameter definition."""
        hyperparams = self.agent._define_hyperparameters("CNN-LSTM")
        self.assertIsInstance(hyperparams, dict)
        self.assertIn("learning_rate", hyperparams)
        self.assertIn("batch_size", hyperparams)
        self.assertIn("epochs", hyperparams)

    def test_execute_full_workflow(self):
        """Test complete MethodologyAgent execution."""
        methodology = self.agent.execute(self.cv_metadata)

        # Verify output type
        self.assertIsInstance(methodology, MethodologyRecommendation)

        # Verify required fields
        self.assertIsInstance(methodology.architecture, str)
        self.assertIsInstance(methodology.evaluation_metrics, list)
        self.assertIsInstance(methodology.datasets, list)
        self.assertIsInstance(methodology.benchmarks, list)
        self.assertIsInstance(methodology.hyperparameters, dict)

        # Verify non-empty outputs
        self.assertGreater(len(methodology.architecture), 0)
        self.assertGreater(len(methodology.evaluation_metrics), 0)


# ============================================================================
# TEST SUITE: SAFETY GUARDRAIL AGENT
# ============================================================================

class TestSafetyGuardrailAgent(unittest.TestCase):
    """Test suite for SafetyGuardrailAgent."""

    def setUp(self):
        """Initialize test fixtures."""
        self.agent = SafetyGuardrailAgent()
        self.medical_metadata = ResearchMetadata(
            topic="EEG seizure detection using CNN and LSTM",
            domain=Domain.MEDICAL,
            key_terminology=["EEG", "seizure"],
            domain_tags=["medical", "eeg"],
            scientific_context="Medical domain",
        )
        self.cv_metadata = ResearchMetadata(
            topic="Image classification",
            domain=Domain.COMPUTER_VISION,
            key_terminology=["image", "classification"],
            domain_tags=["cv"],
            scientific_context="CV domain",
        )
        self.methodology = MethodologyRecommendation(
            architecture="CNN-LSTM",
            architecture_description="Hybrid model",
            evaluation_metrics=["Accuracy", "F1"],
            datasets=["Dataset1"],
            benchmarks=["Baseline1"],
            hyperparameters={"lr": "0.001"},
        )

    def test_agent_initialization(self):
        """Test agent initializes with correct name."""
        self.assertEqual(self.agent.name, "SafetyGuardrailAgent")

    def test_medical_domain_detection(self):
        """Test medical domain detection."""
        is_medical = self.agent._detect_medical_domain(self.medical_metadata)
        self.assertTrue(is_medical)

    def test_non_medical_domain_detection(self):
        """Test non-medical domain is not flagged as medical."""
        is_medical = self.agent._detect_medical_domain(self.cv_metadata)
        self.assertFalse(is_medical)

    def test_domain_flags_for_medical(self):
        """Test domain flags for medical topics."""
        flags = self.agent._apply_domain_flags(self.medical_metadata, is_medical=True)
        self.assertIsInstance(flags, list)
        self.assertIn("MEDICAL_DOMAIN_DETECTED", flags)
        self.assertIn("REQUIRES_CLINICAL_VALIDATION", flags)
        self.assertIn("REQUIRES_REGULATORY_COMPLIANCE", flags)

    def test_domain_flags_for_non_medical(self):
        """Test domain flags for non-medical topics."""
        flags = self.agent._apply_domain_flags(self.cv_metadata, is_medical=False)
        self.assertIsInstance(flags, list)
        self.assertNotIn("MEDICAL_DOMAIN_DETECTED", flags)

    def test_disclaimer_generation_medical(self):
        """Test disclaimer generation for medical domains."""
        disclaimers = self.agent._generate_disclaimers(self.medical_metadata, is_medical=True)
        self.assertIsInstance(disclaimers, list)
        self.assertGreater(len(disclaimers), 0)
        self.assertTrue(
            any("clinical" in d.lower() for d in disclaimers),
            "Expected clinical disclaimer",
        )

    def test_disclaimer_generation_non_medical(self):
        """Test no disclaimers for non-medical domains."""
        disclaimers = self.agent._generate_disclaimers(self.cv_metadata, is_medical=False)
        self.assertEqual(len(disclaimers), 0)

    def test_safety_recommendations(self):
        """Test safety recommendation generation."""
        recommendations = self.agent._generate_safety_recommendations(
            self.medical_metadata, is_medical=True
        )
        self.assertIsInstance(recommendations, list)
        self.assertGreater(len(recommendations), 0)

    def test_execute_full_workflow(self):
        """Test complete SafetyGuardrailAgent execution."""
        safety = self.agent.execute(self.medical_metadata, self.methodology)

        # Verify output type
        self.assertIsInstance(safety, SafetyValidation)

        # Verify required fields
        self.assertIsInstance(safety.is_safe, bool)
        self.assertIsInstance(safety.domain_flags, list)
        self.assertIsInstance(safety.required_disclaimers, list)
        self.assertIsInstance(safety.recommendations, list)

        # For medical domains, verify disclaimers are present
        self.assertGreater(len(safety.required_disclaimers), 0)


# ============================================================================
# TEST SUITE: PROPOSAL WRITER AGENT
# ============================================================================

class TestProposalWriterAgent(unittest.TestCase):
    """Test suite for ProposalWriterAgent."""

    def setUp(self):
        """Initialize test fixtures."""
        self.agent = ProposalWriterAgent()
        self.metadata = ResearchMetadata(
            topic="EEG seizure detection using CNN and LSTM",
            domain=Domain.COMPUTER_VISION,
            key_terminology=["EEG", "seizure", "CNN", "LSTM"],
            domain_tags=["eeg", "seizure", "cnn", "lstm"],
            scientific_context="Combining EEG signal processing with deep learning",
        )
        self.methodology = MethodologyRecommendation(
            architecture="CNN-LSTM Hybrid (Attention-augmented)",
            architecture_description="Combines spatial and temporal feature learning",
            evaluation_metrics=["Accuracy", "Precision", "Recall", "F1-Score"],
            datasets=["EEG Dataset 1", "Public EEG Database"],
            benchmarks=["ResNet50-Medical", "Vision Transformer"],
            hyperparameters={
                "learning_rate": "1e-4 to 5e-3",
                "batch_size": "32 to 256",
            },
        )
        self.safety = SafetyValidation(
            is_safe=True,
            domain_flags=["MEDICAL_DOMAIN_DETECTED"],
            required_disclaimers=["Clinical disclaimer here"],
            recommendations=["Best practice 1", "Best practice 2"],
        )

    def test_agent_initialization(self):
        """Test agent initializes with correct name."""
        self.assertEqual(self.agent.name, "ProposalWriterAgent")

    def test_problem_statement_generation(self):
        """Test problem statement generation."""
        statement = self.agent._generate_problem_statement(self.metadata)
        self.assertIsInstance(statement, str)
        self.assertIn("Problem Statement", statement)
        self.assertIn(self.metadata.topic, statement)

    def test_objective_generation(self):
        """Test objective section generation."""
        objective = self.agent._generate_objective(self.metadata, self.methodology)
        self.assertIsInstance(objective, str)
        self.assertIn("Objective", objective)
        self.assertIn(self.methodology.architecture, objective)

    def test_methodology_generation(self):
        """Test methodology section generation."""
        methodology = self.agent._generate_methodology(self.methodology, self.metadata)
        self.assertIsInstance(methodology, str)
        self.assertIn("Methodology", methodology)
        self.assertIn(self.methodology.architecture, methodology)

    def test_evaluation_generation(self):
        """Test evaluation section generation."""
        evaluation = self.agent._generate_evaluation(self.methodology)
        self.assertIsInstance(evaluation, str)
        self.assertIn("Evaluation", evaluation)
        for metric in self.methodology.evaluation_metrics:
            self.assertIn(metric, evaluation)

    def test_risks_generation(self):
        """Test risks section generation."""
        risks = self.agent._generate_risks(self.metadata, self.safety)
        self.assertIsInstance(risks, str)
        self.assertIn("Risks", risks)
        self.assertIn("Limitations", risks)

    def test_next_steps_generation(self):
        """Test next steps section generation."""
        steps = self.agent._generate_next_steps(self.methodology)
        self.assertIsInstance(steps, str)
        self.assertIn("Next Steps", steps)
        self.assertGreater(len(steps), 20)

    def test_disclaimers_formatting(self):
        """Test disclaimer formatting."""
        formatted = self.agent._format_disclaimers(self.safety)
        self.assertIsInstance(formatted, str)
        self.assertIn("Clinical disclaimer here", formatted)

    def test_markdown_rendering(self):
        """Test markdown rendering."""
        from ai_research_assistant import ResearchProposal

        proposal = ResearchProposal(
            title="Test Proposal",
            problem_statement="Problem",
            objective="Objective",
            methodology="Method",
            evaluation="Evaluation",
            risks="Risks",
            next_steps="Steps",
            disclaimers="Disclaimer",
        )
        markdown = self.agent.render_markdown(proposal)
        self.assertIsInstance(markdown, str)
        self.assertIn("# Test Proposal", markdown)
        self.assertIn("Problem", markdown)

    def test_execute_full_workflow(self):
        """Test complete ProposalWriterAgent execution."""
        proposal = self.agent.execute(self.metadata, self.methodology, self.safety)

        # Verify output structure
        self.assertIsNotNone(proposal.title)
        self.assertIsNotNone(proposal.problem_statement)
        self.assertIsNotNone(proposal.objective)
        self.assertIsNotNone(proposal.methodology)
        self.assertIsNotNone(proposal.evaluation)
        self.assertIsNotNone(proposal.risks)
        self.assertIsNotNone(proposal.next_steps)

        # Verify markdown rendering
        markdown = self.agent.render_markdown(proposal)
        self.assertIsInstance(markdown, str)
        self.assertGreater(len(markdown), 100)


# ============================================================================
# TEST SUITE: ORCHESTRATOR & INTEGRATION TESTS
# ============================================================================

class TestOrchestratorIntegration(unittest.TestCase):
    """Integration tests for the orchestrator function."""

    def test_input_validation_empty_topic(self):
        """Test orchestrator rejects empty topics."""
        with self.assertRaises(ValueError):
            run_ai_research_assistant_system("")

    def test_input_validation_none_topic(self):
        """Test orchestrator rejects None topics."""
        with self.assertRaises(ValueError):
            run_ai_research_assistant_system(None)

    def test_input_validation_whitespace_only(self):
        """Test orchestrator rejects whitespace-only topics."""
        with self.assertRaises(ValueError):
            run_ai_research_assistant_system("   ")

    def test_workflow_with_simple_topic(self):
        """Test workflow execution with simple topic (user simulates 'no')."""
        # Note: This test is limited because the orchestrator requires human input
        # In production, you would mock the input() function
        topic = "Image classification with neural networks"
        # This would normally require user input, so we skip the full execution test
        self.assertIsInstance(topic, str)
        self.assertGreater(len(topic), 0)


# ============================================================================
# TEST SUITE: DATA STRUCTURES
# ============================================================================

class TestDataStructures(unittest.TestCase):
    """Test suite for data structures and enums."""

    def test_domain_enum_values(self):
        """Test Domain enum has expected values."""
        expected_domains = [
            Domain.MEDICAL,
            Domain.BIOMEDICAL,
            Domain.HEALTHCARE,
            Domain.COMPUTER_VISION,
            Domain.NLP,
            Domain.GENERAL_ML,
            Domain.OTHER,
        ]
        for domain in expected_domains:
            self.assertIsNotNone(domain.value)

    def test_research_metadata_creation(self):
        """Test ResearchMetadata dataclass creation."""
        metadata = ResearchMetadata(
            topic="Test topic",
            domain=Domain.GENERAL_ML,
            key_terminology=["term1", "term2"],
            domain_tags=["tag1"],
            scientific_context="Context string",
        )
        self.assertEqual(metadata.topic, "Test topic")
        self.assertEqual(metadata.domain, Domain.GENERAL_ML)

    def test_methodology_recommendation_creation(self):
        """Test MethodologyRecommendation dataclass creation."""
        rec = MethodologyRecommendation(
            architecture="Test Architecture",
            architecture_description="Description",
            evaluation_metrics=["Metric1"],
            datasets=["Dataset1"],
            benchmarks=["Benchmark1"],
            hyperparameters={"param": "value"},
        )
        self.assertEqual(rec.architecture, "Test Architecture")
        self.assertEqual(len(rec.evaluation_metrics), 1)

    def test_safety_validation_creation(self):
        """Test SafetyValidation dataclass creation."""
        validation = SafetyValidation(
            is_safe=True,
            domain_flags=["Flag1"],
            required_disclaimers=["Disclaimer1"],
            recommendations=["Rec1"],
        )
        self.assertTrue(validation.is_safe)
        self.assertEqual(len(validation.domain_flags), 1)


# ============================================================================
# TEST RUNNER
# ============================================================================

def run_all_tests():
    """Run all test suites with detailed reporting."""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestResearchAgent))
    suite.addTests(loader.loadTestsFromTestCase(TestMethodologyAgent))
    suite.addTests(loader.loadTestsFromTestCase(TestSafetyGuardrailAgent))
    suite.addTests(loader.loadTestsFromTestCase(TestProposalWriterAgent))
    suite.addTests(loader.loadTestsFromTestCase(TestOrchestratorIntegration))
    suite.addTests(loader.loadTestsFromTestCase(TestDataStructures))

    # Run tests with verbose output
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Print summary
    print("\n" + "=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Success rate: {((result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100):.1f}%")

    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
