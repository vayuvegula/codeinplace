# Transformer Architecture Visualization with Manim

This project contains animated visualizations of the Transformer architecture using Manim (Mathematical Animation Engine).

## Overview

The `transformer_visualization.py` file contains four main scenes that demonstrate different aspects of the Transformer architecture:

1. **TransformerVisualization** - Complete overview showing:
   - Input embedding process
   - Self-attention mechanism with Q, K, V matrices
   - Complete transformer flow diagram

2. **AttentionMechanism** - Detailed matrix operations showing:
   - Q·K^T computation
   - Scaling by √d_k
   - Softmax application
   - Attention weight calculation

3. **MultiHeadAttention** - Visualization of:
   - Multiple attention heads operating in parallel
   - Concatenation of head outputs
   - Final linear projection

4. **TransformerComplete** - Full architecture showing:
   - Encoder-decoder structure
   - Cross-attention mechanism
   - Information flow between components

## Installation

First, install Manim:

```bash
# Using pip
pip install manim

# Or using conda
conda install -c conda-forge manim
```

For detailed installation instructions, visit: https://docs.manim.community/en/stable/installation.html

## Usage

### Render a specific scene

```bash
# Render the complete transformer visualization
manim -pql transformer_visualization.py TransformerVisualization

# Render the attention mechanism details
manim -pql transformer_visualization.py AttentionMechanism

# Render multi-head attention
manim -pql transformer_visualization.py MultiHeadAttention

# Render complete encoder-decoder architecture
manim -pql transformer_visualization.py TransformerComplete
```

### Quality Options

- `-ql` - Low quality (fastest, 480p)
- `-qm` - Medium quality (720p)
- `-qh` - High quality (1080p)
- `-qk` - 4K quality (2160p)

The `-p` flag plays the video after rendering.

### Render all scenes

```bash
manim -pql transformer_visualization.py
```

## What Each Scene Shows

### 1. TransformerVisualization
- **Part 1**: How text tokens are converted to numerical embeddings
- **Part 2**: Self-attention mechanism with Query, Key, Value matrices
- **Part 3**: Complete flow from input to output through all layers

### 2. AttentionMechanism
Shows the actual matrix mathematics:
- Q (2×2) × K^T (2×2) = QK^T (2×2)
- Scaling: QK^T / √d_k
- Softmax normalization to get attention weights
- These weights determine how much each token "attends to" others

### 3. MultiHeadAttention
Demonstrates how transformers use multiple attention heads:
- 4 parallel attention heads (each learns different patterns)
- Each head processes the input independently
- Outputs are concatenated and projected

### 4. TransformerComplete
Shows the full architecture:
- Encoder stack (processes input sequence)
- Decoder stack (generates output sequence)
- Cross-attention (decoder queries encoder outputs)
- Residual connections and layer normalization

## Key Concepts Visualized

### Matrix Dimensions
- Input: (sequence_length × d_model)
- Embeddings: (vocab_size × d_model)
- Q, K, V weights: (d_model × d_model)
- Attention scores: (sequence_length × sequence_length)

### Attention Formula
```
Attention(Q, K, V) = softmax(QK^T / √d_k) × V
```

### Transformer Flow
```
Input → Embedding → +Positional Encoding
  → Multi-Head Attention → Add & Norm
  → Feed Forward → Add & Norm
  → Output
```

## Educational Use

These visualizations are designed to help understand:

1. How transformers process sequential data using matrices
2. The self-attention mechanism and its computation
3. Why multi-head attention is beneficial
4. The complete information flow in encoder-decoder architectures

Perfect for:
- Machine learning students
- Presentations on transformer architecture
- Teaching neural network concepts
- Understanding papers like "Attention Is All You Need"

## Customization

You can modify the code to:
- Change matrix dimensions
- Adjust colors and styling
- Add more detailed annotations
- Show different sequence lengths
- Visualize specific attention patterns

## Output

By default, videos are saved to `media/videos/transformer_visualization/[quality]/[SceneName].mp4`

## References

- Original Paper: "Attention Is All You Need" (Vaswani et al., 2017)
- Manim Documentation: https://docs.manim.community/
