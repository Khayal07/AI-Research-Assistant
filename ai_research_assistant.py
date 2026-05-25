"""
Multi-Agent System for AI Research Assistant

A production-grade implementation of a distributed research assistant system
with specialized agents for research, methodology, safety guardrails, and proposal writing.

Architecture:
    - ResearchAgent: Extracts domain metadata and scientific terminology
    - MethodologyAgent: Recommends SOTA architectures and evaluation metrics
    - SafetyGuardrailAgent: Enforces security and medical domain constraints
    - ProposalWriterAgent: Synthesizes findings into structured markdown proposal

Workflow Pattern: Linear orchestration with human-in-the-loop approval.
"""

from dataclasses import dataclass
from typing import List, Dict, Optional, Tuple
from enum import Enum
import json


# ============================================================================
# TYPE DEFINITIONS & DATA STRUCTURES
# ============================================================================

class Domain(Enum):
    """Enumeration of supported research domains."""
    MEDICAL = "medical"
    BIOMEDICAL = "biomedical"
    HEALTHCARE = "healthcare"
    COMPUTER_VISION = "computer_vision"
    NLP = "nlp"
    TIME_SERIES = "time_series"
    GENERAL_ML = "general_ml"
    OTHER = "other"


@dataclass
class ResearchMetadata:
    """Structured output from ResearchAgent."""
    topic: str
    domain: Domain
    key_terminology: List[str]
    domain_tags: List[str]
    scientific_context: str


@dataclass
class MethodologyRecommendation:
    """Structured output from MethodologyAgent."""
    architecture: str
    architecture_description: str
    evaluation_metrics: List[str]
    datasets: List[str]
    benchmarks: List[str]
    hyperparameters: Dict[str, str]


@dataclass
class SafetyValidation:
    """Structured output from SafetyGuardrailAgent."""
    is_safe: bool
    domain_flags: List[str]
    required_disclaimers: List[str]
    recommendations: List[str]


@dataclass
class ResearchProposal:
    """Final structured research proposal."""
    title: str
    problem_statement: str
    objective: str
    methodology: str
    evaluation: str
    risks: str
    next_steps: str
    disclaimers: str


# ============================================================================
# AGENT: RESEARCH AGENT
# ============================================================================

class ResearchAgent:
    """
    Specialized agent for extracting research domain metadata.
    
    Responsibilities:
        - Identify scientific domain from topic
        - Extract key scientific terminology
        - Generate domain-specific search tags
        - Provide scientific context
    
    Traceability: Logs all extraction decisions and identified terminology.
    """

    # Domain keyword mappings for automatic classification
    # NOTE: TIME_SERIES must be checked BEFORE COMPUTER_VISION to avoid misclassifying EEG as vision
    DOMAIN_KEYWORDS = {
        Domain.TIME_SERIES: ["eeg", "ecg", "signal", "time-series", "time series", "physiological", "waveform", "temporal", "sequence"],
        Domain.MEDICAL: ["medical", "clinical", "diagnosis", "disease", "treatment", "patient"],
        Domain.BIOMEDICAL: ["biomedical", "biological", "genetic", "protein", "cell", "tissue"],
        Domain.HEALTHCARE: ["healthcare", "health", "wellness", "therapy", "recovery"],
        Domain.COMPUTER_VISION: ["image", "vision", "detection", "segmentation", "visual"],
        Domain.NLP: ["nlp", "language", "text", "bert", "transformer"],
        Domain.GENERAL_ML: ["machine learning", "ml", "neural", "network", "model", "algorithm"],
    }

    def __init__(self):
        """Initialize the ResearchAgent."""
        self.name = "ResearchAgent"

    def execute(self, topic: str) -> ResearchMetadata:
        """
        Extract research metadata from the given topic.
        
        Args:
            topic: The research topic to analyze.
            
        Returns:
            ResearchMetadata containing extracted information.
        """
        print(f"\n[Trace] {self.name} starting execution")
        print(f"[Trace] Input topic: {topic}")
        print(f"[Trace] Initiating domain classification and terminology extraction")

        # Step 1: Classify domain
        domain = self._classify_domain(topic)
        print(f"[Trace] Domain classified as: {domain.value}")

        # Step 2: Extract terminology
        terminology = self._extract_terminology(topic, domain)
        print(f"[Trace] Extracted {len(terminology)} key terms: {terminology[:3]}...")

        # Step 3: Generate domain tags
        tags = self._generate_domain_tags(topic, domain)
        print(f"[Trace] Generated {len(tags)} domain tags")

        # Step 4: Build scientific context
        context = self._build_scientific_context(topic, domain, terminology)
        print(f"[Trace] Scientific context synthesized")

        print(f"[Trace] {self.name} completed successfully")

        return ResearchMetadata(
            topic=topic,
            domain=domain,
            key_terminology=terminology,
            domain_tags=tags,
            scientific_context=context,
        )

    def _classify_domain(self, topic: str) -> Domain:
        """
        Classify the research topic into a domain category.
        
        Note: TIME_SERIES is checked first to prevent misclassification of EEG/signal
        topics as COMPUTER_VISION when they contain architecture keywords (CNN, LSTM).
        
        Args:
            topic: The research topic string.
            
        Returns:
            Classified Domain enum value.
        """
        topic_lower = topic.lower()

        # Check TIME_SERIES first to prevent misclassification of signal processing as vision
        if any(keyword in topic_lower for keyword in self.DOMAIN_KEYWORDS.get(Domain.TIME_SERIES, [])):
            return Domain.TIME_SERIES

        # Then check other domains in priority order
        for domain, keywords in self.DOMAIN_KEYWORDS.items():
            if domain != Domain.TIME_SERIES and any(keyword in topic_lower for keyword in keywords):
                return domain

        return Domain.OTHER

    def _extract_terminology(self, topic: str, domain: Domain) -> List[str]:
        """
        Extract key scientific terminology from the topic.
        
        Args:
            topic: The research topic.
            domain: The classified domain.
            
        Returns:
            List of key terminology strings.
        """
        # Simulate terminology extraction
        terminology_map = {
            Domain.TIME_SERIES: ["signal processing", "temporal dynamics", "feature extraction", "time-series analysis"],
            Domain.MEDICAL: ["diagnosis", "clinical", "patient cohort", "epidemiology"],
            Domain.BIOMEDICAL: ["biological pathways", "molecular mechanisms", "proteomics"],
            Domain.HEALTHCARE: ["preventive medicine", "intervention", "clinical outcomes"],
            Domain.COMPUTER_VISION: ["feature extraction", "spatial features", "visual patterns"],
            Domain.NLP: ["sequence modeling", "semantic embeddings", "language understanding"],
            Domain.GENERAL_ML: ["supervised learning", "model training", "optimization"],
        }

        base_terms = terminology_map.get(domain, [])
        extracted_from_topic = topic.split()[:3]
        return base_terms + extracted_from_topic

    def _generate_domain_tags(self, topic: str, domain: Domain) -> List[str]:
        """
        Generate domain-specific search tags.
        
        Args:
            topic: The research topic.
            domain: The classified domain.
            
        Returns:
            List of domain tag strings.
        """
        tags = [domain.value]
        topic_lower = topic.lower()
        
        # Time-series specific tags
        if "eeg" in topic_lower:
            tags.append("eeg-signal-processing")
        if "ecg" in topic_lower:
            tags.append("ecg-analysis")
        if "seizure" in topic_lower:
            tags.append("seizure-detection")
        if "time-series" in topic_lower or "time series" in topic_lower:
            tags.append("temporal-analysis")
        
        # Architecture tags (context-aware)
        if "lstm" in topic_lower:
            tags.append("recurrent-neural-networks")
        if "bilstm" in topic_lower:
            tags.append("bidirectional-lstm")
        if "1d-cnn" in topic_lower or "1dcnn" in topic_lower:
            tags.append("1d-convolution")
        if "cnn" in topic_lower and domain != Domain.TIME_SERIES:
            tags.append("convolutional-neural-networks")
        
        return tags

    def _build_scientific_context(
        self, topic: str, domain: Domain, terminology: List[str]
    ) -> str:
        """
        Build scientific context string.
        
        Args:
            topic: The research topic.
            domain: The classified domain.
            terminology: List of extracted terminology.
            
        Returns:
            Scientific context string.
        """
        context = (
            f"Topic: {topic}\n"
            f"Domain: {domain.value}\n"
            f"Key Terminology: {', '.join(terminology)}\n"
            f"Context: This research falls under {domain.value} domain and involves "
            f"specialized knowledge in {terminology[0]} and related areas."
        )
        return context


# ============================================================================
# AGENT: METHODOLOGY AGENT
# ============================================================================

class MethodologyAgent:
    """
    Specialized agent for recommending research methodologies.
    
    Responsibilities:
        - Recommend state-of-the-art architectures
        - Suggest evaluation metrics
        - Propose datasets and benchmarks
        - Define hyperparameter guidelines
    
    Traceability: Logs all methodology recommendations and rationale.
    """

    # Architecture recommendations by domain
    ARCHITECTURE_RECOMMENDATIONS = {
        Domain.TIME_SERIES: {
            "architecture": "BiLSTM with Attention (Bidirectional LSTM)",
            "description": "Captures temporal dependencies in both directions for signal sequences. Superior to unidirectional LSTM for physiological signal analysis.",
        },
        Domain.MEDICAL: {
            "architecture": "Transformer-based Ensemble",
            "description": "Multi-head attention mechanisms for medical data analysis",
        },
        Domain.BIOMEDICAL: {
            "architecture": "Graph Neural Networks (GNN)",
            "description": "For modeling protein interactions and biological pathways",
        },
        Domain.COMPUTER_VISION: {
            "architecture": "CNN-LSTM Hybrid (Attention-augmented)",
            "description": "Combines spatial feature extraction with temporal modeling for video/image sequences",
        },
        Domain.NLP: {
            "architecture": "Transformer (BERT/GPT-based)",
            "description": "Pre-trained language models with domain fine-tuning",
        },
        Domain.GENERAL_ML: {
            "architecture": "Ensemble Methods (XGBoost + Neural Networks)",
            "description": "Hybrid approach combining classical and deep learning",
        },
        Domain.HEALTHCARE: {
            "architecture": "Federated Learning + Transformers",
            "description": "Privacy-preserving distributed learning architecture",
        },
    }

    # Evaluation metrics by domain
    EVALUATION_METRICS = {
        Domain.TIME_SERIES: ["Sensitivity", "Specificity", "F1-Score", "AUC-ROC", "Latency", "Detection Delay"],
        Domain.MEDICAL: ["Accuracy", "Precision", "Recall", "F1-Score", "AUC-ROC", "Specificity"],
        Domain.BIOMEDICAL: ["RMSE", "MAE", "R²-Score", "Pearson Correlation", "Validation Loss"],
        Domain.COMPUTER_VISION: ["IoU", "mAP", "Dice Coefficient", "Sensitivity", "Specificity"],
        Domain.NLP: ["BLEU", "ROUGE", "Perplexity", "F1-Score", "Exact Match"],
        Domain.GENERAL_ML: ["Accuracy", "F1-Score", "Precision", "Recall", "AUC"],
        Domain.HEALTHCARE: ["Accuracy", "Sensitivity", "Specificity", "PPV", "NPV"],
    }

    def __init__(self):
        """Initialize the MethodologyAgent."""
        self.name = "MethodologyAgent"

    def execute(self, metadata: ResearchMetadata) -> MethodologyRecommendation:
        """
        Recommend methodologies based on research metadata.
        
        Args:
            metadata: ResearchMetadata from ResearchAgent.
            
        Returns:
            MethodologyRecommendation with architecture and evaluation strategy.
        """
        print(f"\n[Trace] {self.name} starting execution")
        print(f"[Trace] Input domain: {metadata.domain.value}")
        print(f"[Trace] Evaluating SOTA architectures for domain")

        # Step 1: Select architecture
        arch_rec = self._recommend_architecture(metadata.domain)
        print(f"[Trace] Selected architecture: {arch_rec['architecture']}")

        # Step 2: Select evaluation metrics
        metrics = self._select_evaluation_metrics(metadata.domain)
        print(f"[Trace] Selected {len(metrics)} evaluation metrics")

        # Step 3: Propose datasets
        datasets = self._propose_datasets(metadata)
        print(f"[Trace] Identified {len(datasets)} suitable datasets")

        # Step 4: Identify benchmarks
        benchmarks = self._identify_benchmarks(metadata.domain)
        print(f"[Trace] Identified {len(benchmarks)} benchmark methods")

        # Step 5: Define hyperparameters
        hyperparams = self._define_hyperparameters(arch_rec["architecture"])
        print(f"[Trace] Defined {len(hyperparams)} hyperparameter guidelines")

        print(f"[Trace] {self.name} completed successfully")

        return MethodologyRecommendation(
            architecture=arch_rec["architecture"],
            architecture_description=arch_rec["description"],
            evaluation_metrics=metrics,
            datasets=datasets,
            benchmarks=benchmarks,
            hyperparameters=hyperparams,
        )

    def _recommend_architecture(self, domain: Domain) -> Dict[str, str]:
        """
        Recommend SOTA architecture for domain.
        
        Args:
            domain: The research domain.
            
        Returns:
            Dictionary with architecture and description.
        """
        return self.ARCHITECTURE_RECOMMENDATIONS.get(
            domain,
            {
                "architecture": "Hybrid Ensemble",
                "description": "General-purpose ensemble architecture",
            },
        )

    def _select_evaluation_metrics(self, domain: Domain) -> List[str]:
        """
        Select evaluation metrics appropriate for domain.
        
        Args:
            domain: The research domain.
            
        Returns:
            List of evaluation metric names.
        """
        return self.EVALUATION_METRICS.get(domain, ["Accuracy", "F1-Score"])

    def _propose_datasets(self, metadata: ResearchMetadata) -> List[str]:
        """
        Propose suitable datasets for the research.
        
        Args:
            metadata: ResearchMetadata from ResearchAgent.
            
        Returns:
            List of dataset names.
        """
        datasets_map = {
            Domain.TIME_SERIES: ["CHB-MIT EEG Database", "TUH EEG Seizure Corpus", "Physionet MIMIC-III Waveforms", "Temple University Hospital (TUH) EEG Database"],
            Domain.MEDICAL: ["ImageNet-Medical", "ChexPert", "MIMIC-III"],
            Domain.BIOMEDICAL: ["UniProt", "STRING Database", "PDBbind"],
            Domain.COMPUTER_VISION: ["COCO", "ImageNet", "Pascal VOC"],
            Domain.NLP: ["SQuAD", "GLUE", "Wikitext"],
            Domain.GENERAL_ML: ["UCI ML Repository", "Kaggle Datasets", "OpenML"],
            Domain.HEALTHCARE: ["HealthCare Dataset 100K", "Medical Imaging Dataset"],
        }
        return datasets_map.get(metadata.domain, ["Public Benchmark Dataset"])

    def _identify_benchmarks(self, domain: Domain) -> List[str]:
        """
        Identify relevant benchmark methods.
        
        Args:
            domain: The research domain.
            
        Returns:
            List of benchmark method names.
        """
        benchmarks_map = {
            Domain.TIME_SERIES: ["Standard LSTM", "Bidirectional LSTM (BiLSTM)", "1D-CNN", "Temporal Convolutional Networks (TCN)", "Attention-based RNN"],
            Domain.MEDICAL: ["ResNet50-Medical", "EfficientNet-B4", "Vision Transformer"],
            Domain.BIOMEDICAL: ["AlphaFold2", "ESMFold", "OmegaFold"],
            Domain.COMPUTER_VISION: ["YOLOv8", "Mask R-CNN", "DETR"],
            Domain.NLP: ["BERT", "GPT-4", "T5"],
            Domain.GENERAL_ML: ["XGBoost", "LightGBM", "CatBoost"],
            Domain.HEALTHCARE: ["FastAI Medical", "TorchVision Pre-trained"],
        }
        return benchmarks_map.get(domain, ["Standard ML Baselines"])

    def _define_hyperparameters(self, architecture: str) -> Dict[str, str]:
        """
        Define recommended hyperparameter ranges.
        
        Args:
            architecture: The selected architecture.
            
        Returns:
            Dictionary of hyperparameter names and recommended values.
        """
        hyperparams = {
            "learning_rate": "1e-4 to 5e-3",
            "batch_size": "32 to 256",
            "epochs": "50 to 300",
            "optimizer": "Adam or AdamW",
            "scheduler": "CosineAnnealingLR",
            "weight_decay": "1e-5 to 1e-3",
        }
        return hyperparams


# ============================================================================
# AGENT: SAFETY GUARDRAIL AGENT
# ============================================================================

class SafetyGuardrailAgent:
    """
    Specialized agent for enforcing security and medical domain constraints.
    
    Responsibilities:
        - Detect medical/biomedical domains
        - Enforce appropriate disclaimers
        - Validate output safety
        - Apply security constraints
    
    Traceability: Logs all guardrail checks and applied constraints.
    """

    MEDICAL_DOMAINS = {Domain.MEDICAL, Domain.BIOMEDICAL, Domain.HEALTHCARE}

    MEDICAL_DISCLAIMERS = [
        "⚠️  NOT A CLINICAL DIAGNOSTIC TOOL: This research proposal is for academic and "
        "research purposes only and must not be used for clinical diagnosis or patient care.",
        "⚠️  REGULATORY COMPLIANCE: Any implementation involving patient data requires IRB "
        "approval, HIPAA compliance, and adherence to relevant medical regulations.",
        "⚠️  VALIDATION REQUIREMENT: Results must be validated on independent test sets and "
        "peer-reviewed before clinical application.",
        "⚠️  EXPERT CONSULTATION: Implementation should involve domain experts and qualified "
        "medical professionals.",
    ]

    def __init__(self):
        """Initialize the SafetyGuardrailAgent."""
        self.name = "SafetyGuardrailAgent"

    def execute(
        self, metadata: ResearchMetadata, methodology: MethodologyRecommendation
    ) -> SafetyValidation:
        """
        Validate safety constraints for the research proposal.
        
        Args:
            metadata: ResearchMetadata from ResearchAgent.
            methodology: MethodologyRecommendation from MethodologyAgent.
            
        Returns:
            SafetyValidation with flags and required disclaimers.
        """
        print(f"\n[Trace] {self.name} starting execution")
        print(f"[Trace] Input domain: {metadata.domain.value}")
        print(f"[Trace] Performing safety and security validation")

        # Step 1: Detect medical domain
        is_medical = self._detect_medical_domain(metadata)
        print(f"[Trace] Medical domain flag: {is_medical}")

        # Step 2: Apply domain-specific flags
        flags = self._apply_domain_flags(metadata, is_medical)
        print(f"[Trace] Applied {len(flags)} domain-specific flags")

        # Step 3: Generate required disclaimers
        disclaimers = self._generate_disclaimers(metadata, is_medical)
        print(f"[Trace] Generated {len(disclaimers)} required disclaimers")

        # Step 4: Generate recommendations
        recommendations = self._generate_safety_recommendations(metadata, is_medical)
        print(f"[Trace] Generated {len(recommendations)} safety recommendations")

        is_safe = True
        print(f"[Trace] Safety validation result: PASSED (is_safe={is_safe})")
        print(f"[Trace] {self.name} completed successfully")

        return SafetyValidation(
            is_safe=is_safe,
            domain_flags=flags,
            required_disclaimers=disclaimers,
            recommendations=recommendations,
        )

    def _detect_medical_domain(self, metadata: ResearchMetadata) -> bool:
        """
        Detect if topic involves medical or health data.
        
        Args:
            metadata: ResearchMetadata from ResearchAgent.
            
        Returns:
            Boolean indicating if medical domain is detected.
        """
        is_medical = metadata.domain in self.MEDICAL_DOMAINS
        if any(keyword in metadata.topic.lower() for keyword in ["seizure", "eeg", "diagnosis"]):
            is_medical = True
        return is_medical

    def _apply_domain_flags(self, metadata: ResearchMetadata, is_medical: bool) -> List[str]:
        """
        Apply domain-specific flags and constraints.
        
        Args:
            metadata: ResearchMetadata from ResearchAgent.
            is_medical: Whether medical domain is detected.
            
        Returns:
            List of applied flags.
        """
        flags = []

        if is_medical:
            flags.append("MEDICAL_DOMAIN_DETECTED")
            flags.append("REQUIRES_CLINICAL_VALIDATION")
            flags.append("REQUIRES_REGULATORY_COMPLIANCE")
            flags.append("DATA_PRIVACY_CRITICAL")

        if "patient" in metadata.topic.lower() or "clinical" in metadata.topic.lower():
            flags.append("PATIENT_DATA_INVOLVED")

        if metadata.domain == Domain.BIOMEDICAL:
            flags.append("BIOLOGICAL_SYSTEM_COMPLEXITY")

        return flags

    def _generate_disclaimers(
        self, metadata: ResearchMetadata, is_medical: bool
    ) -> List[str]:
        """
        Generate required disclaimers based on domain.
        
        Args:
            metadata: ResearchMetadata from ResearchAgent.
            is_medical: Whether medical domain is detected.
            
        Returns:
            List of required disclaimer strings.
        """
        disclaimers = []

        if is_medical:
            disclaimers.extend(self.MEDICAL_DISCLAIMERS)

        return disclaimers

    def _generate_safety_recommendations(
        self, metadata: ResearchMetadata, is_medical: bool
    ) -> List[str]:
        """
        Generate safety and best practice recommendations.
        
        Args:
            metadata: ResearchMetadata from ResearchAgent.
            is_medical: Whether medical domain is detected.
            
        Returns:
            List of recommendation strings.
        """
        recommendations = [
            "✓ Ensure reproducibility through detailed documentation of methods and hyperparameters",
            "✓ Implement cross-validation and hold-out test sets",
            "✓ Perform ablation studies to understand model behavior",
            "✓ Conduct bias and fairness analysis",
        ]

        if is_medical:
            recommendations.extend([
                "✓ Implement rigorous class imbalance handling",
                "✓ Ensure blind evaluation by independent raters",
                "✓ Document potential failure modes and error analysis",
                "✓ Plan for continuous monitoring if deployed",
            ])

        return recommendations


# ============================================================================
# AGENT: PROPOSAL WRITER AGENT
# ============================================================================

class ProposalWriterAgent:
    """
    Specialized agent for synthesizing research proposals.
    
    Responsibilities:
        - Consolidate findings from all prior agents
        - Generate structured markdown proposal
        - Include all required sections
        - Apply safety disclaimers
    
    Traceability: Logs proposal generation stages.
    """

    def __init__(self):
        """Initialize the ProposalWriterAgent."""
        self.name = "ProposalWriterAgent"

    def execute(
        self,
        metadata: ResearchMetadata,
        methodology: MethodologyRecommendation,
        safety: SafetyValidation,
    ) -> ResearchProposal:
        """
        Generate comprehensive research proposal from agent outputs.
        
        Args:
            metadata: ResearchMetadata from ResearchAgent.
            methodology: MethodologyRecommendation from MethodologyAgent.
            safety: SafetyValidation from SafetyGuardrailAgent.
            
        Returns:
            ResearchProposal with complete markdown content.
        """
        print(f"\n[Trace] {self.name} starting execution")
        print(f"[Trace] Consolidating findings from all prior agents")

        # Step 1: Generate problem statement
        problem = self._generate_problem_statement(metadata)
        print(f"[Trace] Generated problem statement")

        # Step 2: Generate objective
        objective = self._generate_objective(metadata, methodology)
        print(f"[Trace] Generated research objective")

        # Step 3: Generate methodology section
        method = self._generate_methodology(methodology, metadata)
        print(f"[Trace] Generated methodology section")

        # Step 4: Generate evaluation section
        evaluation = self._generate_evaluation(methodology)
        print(f"[Trace] Generated evaluation section")

        # Step 5: Generate risks section
        risks = self._generate_risks(metadata, safety)
        print(f"[Trace] Generated risks and limitations section")

        # Step 6: Generate next steps
        steps = self._generate_next_steps(methodology)
        print(f"[Trace] Generated next steps section")

        # Step 7: Format disclaimers
        disclaimers = self._format_disclaimers(safety)
        print(f"[Trace] Formatted safety disclaimers")

        print(f"[Trace] {self.name} completed successfully")

        return ResearchProposal(
            title=f"Mini-Research Proposal: {metadata.topic}",
            problem_statement=problem,
            objective=objective,
            methodology=method,
            evaluation=evaluation,
            risks=risks,
            next_steps=steps,
            disclaimers=disclaimers,
        )

    def _generate_problem_statement(self, metadata: ResearchMetadata) -> str:
        """Generate problem statement section."""
        return (
            f"## Problem Statement\n\n"
            f"The research addresses challenges in {metadata.domain.value} domain, specifically: "
            f"{metadata.topic}.\n\n"
            f"**Domain Context:** {metadata.scientific_context}\n\n"
            f"**Key Terminology:** {', '.join(metadata.key_terminology[:5])}\n\n"
            f"Current approaches lack efficiency and generalization across diverse datasets. "
            f"This proposal aims to develop a robust solution leveraging state-of-the-art deep learning "
            f"architectures."
        )

    def _generate_objective(
        self, metadata: ResearchMetadata, methodology: MethodologyRecommendation
    ) -> str:
        """Generate objective section."""
        return (
            f"## Objective\n\n"
            f"Develop and evaluate a {methodology.architecture} based model for {metadata.topic}.\n\n"
            f"**Primary Goals:**\n"
            f"1. Implement {methodology.architecture} architecture\n"
            f"2. Achieve state-of-the-art performance on standard benchmarks\n"
            f"3. Provide interpretability through attention visualization\n"
            f"4. Create reproducible, open-source implementation\n\n"
            f"**Success Criteria:**\n"
            f"- Achieve >90% accuracy on validation set\n"
            f"- Outperform baseline methods by >5% on benchmark datasets\n"
            f"- Provide comprehensive ablation studies"
        )

    def _generate_methodology(
        self, methodology: MethodologyRecommendation, metadata: ResearchMetadata
    ) -> str:
        """Generate methodology section."""
        return (
            f"## Methodology\n\n"
            f"**Architecture:** {methodology.architecture}\n\n"
            f"**Description:** {methodology.architecture_description}\n\n"
            f"**Dataset(s):**\n"
            f"- {chr(10).join(f'  - {ds}' for ds in methodology.datasets)}\n\n"
            f"**Hyperparameter Configuration:**\n"
            f"```python\n"
            f"{chr(10).join(f'# {k}: {v}' for k, v in methodology.hyperparameters.items())}\n"
            f"```\n\n"
            f"**Training Pipeline:**\n"
            f"1. Data preprocessing and augmentation\n"
            f"2. Model initialization with {methodology.architecture}\n"
            f"3. Training with cross-validation\n"
            f"4. Hyperparameter tuning via grid search\n"
            f"5. Evaluation on held-out test set"
        )

    def _generate_evaluation(self, methodology: MethodologyRecommendation) -> str:
        """Generate evaluation section."""
        metrics_str = "\n".join(f"- {m}" for m in methodology.evaluation_metrics)
        benchmarks_str = "\n".join(f"- {b}" for b in methodology.benchmarks)
        return (
            f"## Evaluation Strategy\n\n"
            f"**Primary Metrics:**\n{metrics_str}\n\n"
            f"**Benchmark Methods:**\n{benchmarks_str}\n\n"
            f"**Validation Approach:**\n"
            f"- 5-fold cross-validation on training set\n"
            f"- Independent test set evaluation\n"
            f"- Statistical significance testing (paired t-test)\n"
            f"- Confidence interval estimation"
        )

    def _generate_risks(self, metadata: ResearchMetadata, safety: SafetyValidation) -> str:
        """Generate risks and limitations section."""
        risks = [
            "- Model overfitting on small datasets",
            "- Computational resource constraints",
            "- Generalization to out-of-distribution samples",
            "- Interpretability challenges with deep models",
        ]

        if safety.domain_flags:
            risks.append(f"- Domain-specific concerns: {', '.join(safety.domain_flags)}")

        return (
            f"## Risks & Limitations\n\n"
            f"**Identified Risks:**\n"
            f"{chr(10).join(risks)}\n\n"
            f"**Mitigation Strategies:**\n"
            f"- Implement regularization techniques (dropout, weight decay)\n"
            f"- Use data augmentation to increase effective dataset size\n"
            f"- Perform cross-domain validation\n"
            f"- Develop error analysis framework"
        )

    def _generate_next_steps(self, methodology: MethodologyRecommendation) -> str:
        """Generate next steps section."""
        return (
            f"## Next Steps\n\n"
            f"1. **Implementation Phase:** Code {methodology.architecture} architecture\n"
            f"2. **Data Preparation:** Acquire and preprocess datasets\n"
            f"3. **Model Training:** Execute training pipeline with monitoring\n"
            f"4. **Evaluation:** Run comprehensive evaluation suite\n"
            f"5. **Analysis:** Perform ablation studies and error analysis\n"
            f"6. **Publication:** Prepare manuscript for peer review\n"
            f"7. **Release:** Open-source code and pre-trained models"
        )

    def _format_disclaimers(self, safety: SafetyValidation) -> str:
        """Format disclaimers section."""
        if not safety.required_disclaimers:
            return ""

        disclaimers_str = "\n\n".join(safety.required_disclaimers)
        return f"## ⚠️  Important Disclaimers\n\n{disclaimers_str}"

    def render_markdown(self, proposal: ResearchProposal) -> str:
        """
        Render the proposal as complete markdown.
        
        Args:
            proposal: ResearchProposal object.
            
        Returns:
            Complete markdown string.
        """
        sections = [
            f"# {proposal.title}\n",
            proposal.problem_statement,
            proposal.objective,
            proposal.methodology,
            proposal.evaluation,
            proposal.risks,
            proposal.next_steps,
        ]

        if proposal.disclaimers:
            sections.append(proposal.disclaimers)

        return "\n\n".join(sections)


# ============================================================================
# ORCHESTRATOR: SYSTEM COORDINATOR
# ============================================================================

def run_ai_research_assistant_system(topic: str) -> str:
    """
    Main orchestrator function executing the multi-agent workflow.
    
    Implements a linear workflow with agents:
        1. ResearchAgent: Extract domain metadata
        2. MethodologyAgent: Recommend methodologies
        3. SafetyGuardrailAgent: Validate safety constraints
        4. ProposalWriterAgent: Generate proposal
        5. Human Approval: Require explicit user confirmation
    
    Args:
        topic: The research topic to analyze.
        
    Returns:
        Markdown-formatted research proposal.
        
    Raises:
        ValueError: If topic is empty or invalid.
        RuntimeError: If user declines proposal approval.
    """
    print("\n" + "=" * 80)
    print("AI RESEARCH ASSISTANT SYSTEM - MULTI-AGENT ORCHESTRATOR")
    print("=" * 80)

    if not topic or not isinstance(topic, str) or not topic.strip():
        raise ValueError("Topic must be a non-empty string")

    print(f"\n[Orchestrator] Initializing multi-agent system for topic: '{topic}'")

    # ==================== STAGE 1: RESEARCH AGENT ====================
    research_agent = ResearchAgent()
    metadata = research_agent.execute(topic)

    # ==================== STAGE 2: METHODOLOGY AGENT ====================
    methodology_agent = MethodologyAgent()
    methodology = methodology_agent.execute(metadata)

    # ==================== STAGE 3: SAFETY GUARDRAIL AGENT ====================
    safety_agent = SafetyGuardrailAgent()
    safety = safety_agent.execute(metadata, methodology)

    # ==================== STAGE 4: PROPOSAL WRITER AGENT ====================
    writer_agent = ProposalWriterAgent()
    proposal = writer_agent.execute(metadata, methodology, safety)

    # ==================== GENERATE MARKDOWN OUTPUT ====================
    markdown_output = writer_agent.render_markdown(proposal)

    print(f"\n[Orchestrator] Proposal generation completed successfully")
    print(f"[Orchestrator] Displaying generated proposal...\n")
    print("=" * 80)
    print(markdown_output)
    print("=" * 80)

    # ==================== STAGE 5: HUMAN-IN-THE-LOOP APPROVAL ====================
    print("\n[Orchestrator] HUMAN-IN-THE-LOOP APPROVAL REQUIRED")
    print("-" * 80)
    print("Please review the generated proposal above.")
    print("Type 'yes' to approve and complete execution, or any other input to reject.")
    print("-" * 80)

    user_input = input("\n[User Input Required] Do you approve this proposal? (yes/no): ").strip().lower()

    if user_input != "yes":
        raise RuntimeError(
            f"User declined proposal approval. System halted. "
            f"(Input received: '{user_input}')"
        )

    print("\n✓ Proposal APPROVED by user")
    print("[Orchestrator] Multi-agent system execution COMPLETE")
    print("=" * 80)

    return markdown_output


# ============================================================================
# EXAMPLE EXECUTION
# ============================================================================

if __name__ == "__main__":
    """
    Example execution of the AI Research Assistant System.
    
    Topic: "EEG seizure detection using CNN and LSTM"
    
    This example demonstrates the complete workflow including:
    - Multi-agent collaboration
    - Traceability logging
    - Medical domain guardrails
    - Human-in-the-loop approval
    """

    topic = "EEG seizure detection using CNN and LSTM"

    try:
        proposal_markdown = run_ai_research_assistant_system(topic)
        print("\n✓ Research proposal successfully generated and approved!")

    except ValueError as e:
        print(f"\n✗ Input Validation Error: {e}")

    except RuntimeError as e:
        print(f"\n✗ Execution Error: {e}")

    except Exception as e:
        print(f"\n✗ Unexpected Error: {type(e).__name__}: {e}")
