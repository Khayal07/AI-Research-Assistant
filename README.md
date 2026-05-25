# AI Research Assistant - Multi-Agent System

A production-grade, modular multi-agent system for automated research proposal generation. Implements specialized agents with strict safety guardrails, traceability logging, and human-in-the-loop approval.

## 🏗️ Architecture Overview

The system is built on a **distributed agent architecture** with four specialized agents working in a linear orchestrated workflow:

```
┌─────────────────────────────────────────────────────────────┐
│                   RESEARCH TOPIC (Input)                    │
└────────────────┬────────────────────────────────────────────┘
                 │
                 ▼
        ┌─────────────────────┐
        │  ResearchAgent      │
        │  - Domain classify  │
        │  - Terminology      │
        │  - Domain tags      │
        │  - Scientific ctx   │
        └────────┬────────────┘
                 │ ResearchMetadata
                 ▼
        ┌─────────────────────┐
        │ MethodologyAgent    │
        │ - Architecture      │
        │ - Metrics           │
        │ - Datasets          │
        │ - Benchmarks        │
        └────────┬────────────┘
                 │ MethodologyRecommendation
                 ▼
        ┌─────────────────────┐
        │SafetyGuardrailAgent │
        │ - Medical detection │
        │ - Disclaimers       │
        │ - Flags & warnings  │
        │ - Recommendations   │
        └────────┬────────────┘
                 │ SafetyValidation
                 ▼
        ┌─────────────────────┐
        │ProposalWriterAgent  │
        │ - Problem statement │
        │ - Objectives        │
        │ - Methodology       │
        │ - Evaluation        │
        │ - Risks & Limits    │
        │ - Next steps        │
        └────────┬────────────┘
                 │ ResearchProposal
                 ▼
        ┌─────────────────────┐
        │  Human-in-the-Loop  │
        │  Approval Required   │
        └────────┬────────────┘
                 │
                 ▼
    ┌──────────────────────────────┐
    │  Markdown Proposal (Output)   │
    └──────────────────────────────┘
```

## 🎯 Key Features

### 1. **Multi-Agent Specialization**
Each agent has a single, well-defined responsibility:
- **ResearchAgent**: Domain understanding and metadata extraction
- **MethodologyAgent**: State-of-the-art architecture recommendations
- **SafetyGuardrailAgent**: Medical domain protection and compliance
- **ProposalWriterAgent**: Structured proposal generation

### 2. **Complete Traceability**
Every agent logs its execution steps with `[Trace]` markers:
- Input validation
- Processing decisions
- Tool consideration
- Decision-making loops
- Completion status

### 3. **Safety & Guardrails**
- **Medical Domain Detection**: Automatic identification of health/biomedical topics
- **Mandatory Disclaimers**: Injection of clinical validation warnings
- **Regulatory Awareness**: HIPAA, IRB approval requirements highlighted
- **Bias & Fairness Checks**: Recommended mitigation strategies

### 4. **Human-in-the-Loop Pattern**
- Programmatic pause after proposal generation
- Explicit user approval required (`yes` confirmation)
- Graceful handling of rejection
- Audit trail of approval

### 5. **Production-Grade Code**
- **Type Hints**: Full type annotations throughout
- **Dataclasses**: Structured data representations
- **Docstrings**: Comprehensive documentation for every class/method
- **Error Handling**: Proper exception handling and validation
- **OOP Design**: Clean separation of concerns

## 📦 Installation & Usage

### Prerequisites
```bash
Python 3.8+
```

### Running the System

#### Basic Usage
```python
from ai_research_assistant import run_ai_research_assistant_system

topic = "EEG seizure detection using CNN and LSTM"
proposal = run_ai_research_assistant_system(topic)
```

#### Command Line Execution
```bash
python ai_research_assistant.py
```

When prompted, type `yes` to approve the proposal or any other input to reject.

## 🔧 System Components

### ResearchAgent
**Purpose**: Extract domain metadata from research topics

**Methods**:
- `execute(topic)` - Main execution method
- `_classify_domain(topic)` - Domain enumeration
- `_extract_terminology(topic, domain)` - Scientific term extraction
- `_generate_domain_tags(topic, domain)` - SEO/search tag generation
- `_build_scientific_context(...)` - Context synthesis

**Output**: `ResearchMetadata`
- domain: Enum (MEDICAL, BIOMEDICAL, HEALTHCARE, COMPUTER_VISION, NLP, TIME_SERIES, GENERAL_ML, OTHER)
- key_terminology: List of scientific terms
- domain_tags: Searchable tags
- scientific_context: Textual context

### MethodologyAgent
**Purpose**: Recommend state-of-the-art methodologies

**Methods**:
- `execute(metadata)` - Main execution method
- `_recommend_architecture(domain)` - SOTA architecture selection
- `_select_evaluation_metrics(domain)` - Metric selection
- `_propose_datasets(metadata)` - Dataset recommendations
- `_identify_benchmarks(domain)` - Benchmark methods
- `_define_hyperparameters(architecture)` - Hyperparameter guidelines

**Output**: `MethodologyRecommendation`
- architecture: String (e.g., "CNN-LSTM Hybrid")
- evaluation_metrics: List of metrics
- datasets: List of dataset names
- benchmarks: List of baseline methods
- hyperparameters: Dict of param ranges

### SafetyGuardrailAgent
**Purpose**: Enforce security and compliance constraints

**Methods**:
- `execute(metadata, methodology)` - Main validation
- `_detect_medical_domain(metadata)` - Medical domain detection
- `_apply_domain_flags(metadata, is_medical)` - Security flags
- `_generate_disclaimers(metadata, is_medical)` - Disclaimer generation
- `_generate_safety_recommendations(...)` - Best practices

**Output**: `SafetyValidation`
- is_safe: Boolean safety status
- domain_flags: List of detected constraints
- required_disclaimers: Clinical/legal disclaimers
- recommendations: Safety best practices

**Medical Domain Disclaimers** (Auto-injected):
1. NOT A CLINICAL DIAGNOSTIC TOOL
2. REGULATORY COMPLIANCE (HIPAA, IRB)
3. VALIDATION REQUIREMENT
4. EXPERT CONSULTATION

### ProposalWriterAgent
**Purpose**: Synthesize findings into structured proposal

**Methods**:
- `execute(metadata, methodology, safety)` - Main synthesis
- `_generate_problem_statement(metadata)`
- `_generate_objective(metadata, methodology)`
- `_generate_methodology(methodology, metadata)`
- `_generate_evaluation(methodology)`
- `_generate_risks(metadata, safety)`
- `_generate_next_steps(methodology)`
- `_format_disclaimers(safety)`
- `render_markdown(proposal)` - Final markdown rendering

**Output**: `ResearchProposal`
- title: Proposal title
- problem_statement: Problem definition
- objective: Research objectives
- methodology: Technical approach
- evaluation: Metrics and benchmarks
- risks: Identified risks and mitigations
- next_steps: Implementation roadmap
- disclaimers: Safety disclaimers

## 📊 Example Output

When executed with topic `"EEG seizure detection using CNN and LSTM"`, the system generates:

1. **Domain Classification**: TIME_SERIES (Signal Processing) + MEDICAL
2. **Architecture Recommendation**: BiLSTM with Attention (Bidirectional LSTM)
3. **Evaluation Metrics**: Sensitivity, Specificity, F1-Score, AUC-ROC, Latency, Detection Delay
4. **Recommended Datasets**: CHB-MIT EEG Database, TUH EEG Seizure Corpus, Physionet MIMIC-III Waveforms
5. **Benchmark Methods**: Standard LSTM, BiLSTM, 1D-CNN, Temporal Convolutional Networks (TCN), Attention-based RNN
6. **Safety Flags**: MEDICAL_DOMAIN_DETECTED, REQUIRES_CLINICAL_VALIDATION, DATA_PRIVACY_CRITICAL
7. **Medical Disclaimers**: 4 mandatory disclaimers injected
8. **Structured Proposal**: 7-section markdown document with signal processing methodology

## 🧬 Supported Research Domains

The system supports 8 distinct research domains with specialized recommendations:

### 1. **TIME_SERIES** (Signal Processing)
- **Keywords**: EEG, ECG, signal, time-series, physiological, waveform, temporal, sequence
- **Typical Applications**: Seizure detection, arrhythmia classification, sensor data analysis
- **Recommended Architecture**: BiLSTM with Attention, 1D-CNN, Temporal CNNs (TCN)
- **Key Metrics**: Sensitivity, Specificity, F1-Score, AUC-ROC, Latency, Detection Delay
- **Benchmark Datasets**: CHB-MIT EEG Database, TUH EEG Seizure Corpus, MIMIC-III Waveforms
- **Benchmark Methods**: Standard LSTM, BiLSTM, 1D-CNN, TCN, Attention-based RNN

### 2. **MEDICAL** (General Medical Research)
- **Keywords**: clinical, diagnosis, medical, patient, treatment
- **Recommended Architecture**: Transformer-based Ensemble
- **Key Metrics**: Accuracy, Precision, Recall, F1-Score, AUC-ROC, Specificity
- **Special Handling**: Mandatory clinical disclaimers, HIPAA considerations

### 3. **BIOMEDICAL** (Molecular/Genetic Research)
- **Keywords**: protein, genetic, molecular, biological, drug
- **Recommended Metrics**: RMSE, MAE, R²-Score, Pearson Correlation
- **Typical Applications**: Protein structure prediction, drug discovery

### 4. **COMPUTER_VISION** (Image/Video Analysis)
- **Keywords**: image, object detection, CNN, segmentation, visual
- **Recommended Architecture**: CNN-LSTM
- **Key Metrics**: IoU, mAP, Dice Coefficient, Sensitivity, Specificity
- **Benchmark Methods**: YOLOv8, Mask R-CNN, DETR

### 5. **NLP** (Natural Language Processing)
- **Keywords**: BERT, language, text, transformer, NLP
- **Key Metrics**: BLEU, ROUGE, Perplexity, F1-Score, Exact Match
- **Benchmark Methods**: BERT, GPT-4, T5

### 6. **HEALTHCARE** (Healthcare Systems)
- **Keywords**: health, hospital, patient care, electronic health records
- **Key Metrics**: Accuracy, Sensitivity, Specificity, PPV, NPV

### 7. **GENERAL_ML** (General Machine Learning)
- **Default domain for unspecified ML topics**
- **Key Metrics**: Accuracy, F1-Score, Precision, Recall, AUC

### 8. **OTHER** (Uncategorized)
- **Default domain for topics outside recognized categories**

## 🔒 Security & Compliance

### Medical Domain Handling
```
Detected Domain: MEDICAL
├─ Flag: REQUIRES_CLINICAL_VALIDATION
├─ Flag: REQUIRES_REGULATORY_COMPLIANCE
├─ Flag: DATA_PRIVACY_CRITICAL
└─ Disclaimer: NOT A CLINICAL DIAGNOSTIC TOOL
```

### Human-in-the-Loop Approval
```
[Orchestrator] HUMAN-IN-THE-LOOP APPROVAL REQUIRED
Please review the generated proposal above.
Type 'yes' to approve and complete execution, or any other input to reject.
[User Input Required] Do you approve this proposal? (yes/no):
```

## 🧪 Testing & Validation

Run the test suite:
```bash
python test_ai_research_assistant.py
```

Test coverage includes:
- Domain classification accuracy
- Terminology extraction
- Medical domain detection
- Disclaimer generation
- Proposal generation
- Error handling
- Type validation

## 🏆 Design Principles

1. **Single Responsibility**: Each agent owns one concern
2. **Composition Over Inheritance**: Data-driven workflow, not class hierarchy
3. **Type Safety**: Full type hints for IDE support
4. **Explicit Logging**: [Trace] markers at every decision point
5. **Error Recovery**: Proper exception handling with meaningful messages
6. **Documentation**: Docstrings for every public interface
7. **Testability**: Pure functions with clear inputs/outputs

## 📝 Extending the System

### Adding a New Agent
```python
class CustomAgent:
    def __init__(self):
        self.name = "CustomAgent"
    
    def execute(self, input_data) -> OutputDataclass:
        print(f"[Trace] {self.name} starting execution")
        # Implementation
        print(f"[Trace] {self.name} completed successfully")
        return OutputDataclass(...)
```

### Adding a New Domain
```python
# In Domain enum:
DOMAIN.QUANTUM = "quantum_computing"

# In agent mappings:
DOMAIN_KEYWORDS[Domain.QUANTUM] = ["quantum", "qubit", "entanglement"]
ARCHITECTURE_RECOMMENDATIONS[Domain.QUANTUM] = {...}
EVALUATION_METRICS[Domain.QUANTUM] = [...]
```

### Custom Orchestration
Replace the linear workflow with custom logic in `run_ai_research_assistant_system()`.

## 🐛 Error Handling

```python
try:
    proposal = run_ai_research_assistant_system("Invalid\x00topic")
except ValueError as e:
    print(f"Input validation failed: {e}")

try:
    proposal = run_ai_research_assistant_system("Some topic")
    # User types 'no' at approval prompt
except RuntimeError as e:
    print(f"User rejected proposal: {e}")
```

## 📚 References

- **Architecture Patterns**: Domain-Driven Design, Microservices
- **AI/ML**: SOTA methods in CV, NLP, Medical AI
- **Regulatory**: HIPAA, FDA Software as a Medical Device (SaMD)
- **Safety**: AI Ethics, Responsible AI, Fairness & Bias

## 📄 License

This implementation is provided as educational and research material.

## 🤝 Contributing

Contributions welcome! Please ensure:
- Type hints on all new code
- Comprehensive docstrings
- [Trace] logging for traceability
- Unit tests for new features
- Adherence to existing code style

## 📧 Contact

For questions or suggestions, please refer to the documentation above.

---

**Last Updated**: 2026-05-25
**Version**: 1.0.0
**Status**: Production-Ready
