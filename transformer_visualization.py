"""
Manim Simulation of Transformer Architecture using Matrices
This visualization shows the key components of a transformer:
- Input embeddings
- Positional encoding
- Self-attention mechanism (Q, K, V matrices)
- Attention computation
- Feed-forward network
"""

from manim import *
import numpy as np


class TransformerVisualization(Scene):
    def construct(self):
        # Title
        title = Text("Transformer Architecture", font_size=48, color=BLUE)
        self.play(Write(title))
        self.wait()
        self.play(title.animate.to_edge(UP))

        # Part 1: Input Embedding
        self.show_input_embedding()
        self.wait(2)
        self.clear()

        # Part 2: Self-Attention Mechanism
        self.show_self_attention()
        self.wait(2)
        self.clear()

        # Part 3: Complete Flow
        self.show_complete_flow()
        self.wait(2)

    def show_input_embedding(self):
        """Show how input tokens are converted to embeddings"""
        section_title = Text("Step 1: Input Embedding", font_size=36, color=YELLOW)
        section_title.to_edge(UP)
        self.play(Write(section_title))

        # Input tokens
        tokens = Text("['Hello', 'World']", font_size=24)
        tokens.shift(UP * 2)
        self.play(Write(tokens))

        arrow1 = Arrow(tokens.get_bottom(), tokens.get_bottom() + DOWN * 0.5, color=WHITE)
        self.play(Create(arrow1))

        # Embedding matrix
        embed_label = Text("Embedding Matrix (Vocab × d_model)", font_size=20, color=GREEN)
        embed_label.next_to(arrow1, DOWN)

        embed_matrix = Matrix(
            [["0.2", "0.5", "0.1", "0.8"],
             ["0.7", "0.3", "0.9", "0.2"],
             ["...", "...", "...", "..."]],
            left_bracket="[",
            right_bracket="]"
        ).scale(0.6)
        embed_matrix.next_to(embed_label, DOWN)

        self.play(Write(embed_label), Create(embed_matrix))

        arrow2 = Arrow(embed_matrix.get_bottom(), embed_matrix.get_bottom() + DOWN * 0.5, color=WHITE)
        self.play(Create(arrow2))

        # Output embeddings
        output_label = Text("Token Embeddings (seq_len × d_model)", font_size=20, color=BLUE)
        output_label.next_to(arrow2, DOWN)

        output_matrix = Matrix(
            [["0.2", "0.5", "0.1", "0.8"],
             ["0.7", "0.3", "0.9", "0.2"]],
            left_bracket="[",
            right_bracket="]"
        ).scale(0.6)
        output_matrix.next_to(output_label, DOWN)

        self.play(Write(output_label), Create(output_matrix))
        self.wait()

    def show_self_attention(self):
        """Show the self-attention mechanism with Q, K, V matrices"""
        section_title = Text("Step 2: Self-Attention Mechanism", font_size=36, color=YELLOW)
        section_title.to_edge(UP)
        self.play(Write(section_title))

        # Input matrix X
        x_label = Text("Input X (2×4)", font_size=20, color=WHITE)
        x_label.shift(UP * 2.5 + LEFT * 4)

        x_matrix = Matrix(
            [["x₁₁", "x₁₂", "x₁₃", "x₁₄"],
             ["x₂₁", "x₂₂", "x₂₃", "x₂₄"]],
            left_bracket="[",
            right_bracket="]"
        ).scale(0.5)
        x_matrix.next_to(x_label, DOWN)

        self.play(Write(x_label), Create(x_matrix))

        # Weight matrices
        wq_group = self.create_weight_matrix("Wq", UP * 1 + LEFT * 4, BLUE)
        wk_group = self.create_weight_matrix("Wk", UP * 1, GREEN)
        wv_group = self.create_weight_matrix("Wv", UP * 1 + RIGHT * 4, RED)

        self.play(
            Create(wq_group),
            Create(wk_group),
            Create(wv_group)
        )

        # Show Q, K, V computation
        self.wait()

        q_label = Text("Q = X·Wq", font_size=18, color=BLUE)
        q_label.shift(DOWN * 0.5 + LEFT * 4)
        k_label = Text("K = X·Wk", font_size=18, color=GREEN)
        k_label.shift(DOWN * 0.5)
        v_label = Text("V = X·Wv", font_size=18, color=RED)
        v_label.shift(DOWN * 0.5 + RIGHT * 4)

        self.play(Write(q_label), Write(k_label), Write(v_label))

        # Attention formula
        self.wait()
        attention_formula = MathTex(
            r"\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V",
            font_size=32,
            color=YELLOW
        )
        attention_formula.shift(DOWN * 1.5)
        self.play(Write(attention_formula))

        # Show attention scores computation
        self.wait()
        scores_label = Text("Attention Scores", font_size=20, color=ORANGE)
        scores_label.shift(DOWN * 2.5)

        scores_matrix = Matrix(
            [["0.6", "0.4"],
             ["0.3", "0.7"]],
            left_bracket="[",
            right_bracket="]"
        ).scale(0.6)
        scores_matrix.next_to(scores_label, DOWN)

        self.play(Write(scores_label), Create(scores_matrix))
        self.wait()

    def create_weight_matrix(self, name, position, color):
        """Helper function to create weight matrix visualization"""
        label = Text(f"{name} (4×4)", font_size=16, color=color)
        label.move_to(position)

        matrix = Matrix(
            [["·", "·", "·", "·"],
             ["·", "·", "·", "·"],
             ["·", "·", "·", "·"],
             ["·", "·", "·", "·"]],
            left_bracket="[",
            right_bracket="]"
        ).scale(0.4)
        matrix.next_to(label, DOWN, buff=0.2)

        group = VGroup(label, matrix)
        return group

    def show_complete_flow(self):
        """Show the complete transformer flow"""
        section_title = Text("Complete Transformer Flow", font_size=36, color=YELLOW)
        section_title.to_edge(UP)
        self.play(Write(section_title))

        # Create a flowchart
        box_height = 0.6
        box_width = 3

        # Input
        input_box = Rectangle(height=box_height, width=box_width, color=BLUE, fill_opacity=0.3)
        input_text = Text("Input Embedding", font_size=18)
        input_group = VGroup(input_box, input_text)
        input_group.shift(UP * 2.5)

        # Positional Encoding
        pos_box = Rectangle(height=box_height, width=box_width, color=GREEN, fill_opacity=0.3)
        pos_text = Text("+ Positional Encoding", font_size=18)
        pos_group = VGroup(pos_box, pos_text)
        pos_group.next_to(input_group, DOWN, buff=0.3)

        # Multi-Head Attention
        mha_box = Rectangle(height=box_height, width=box_width, color=PURPLE, fill_opacity=0.3)
        mha_text = Text("Multi-Head Attention", font_size=18)
        mha_group = VGroup(mha_box, mha_text)
        mha_group.next_to(pos_group, DOWN, buff=0.3)

        # Add & Norm 1
        norm1_box = Rectangle(height=box_height, width=box_width, color=ORANGE, fill_opacity=0.3)
        norm1_text = Text("Add & Normalize", font_size=18)
        norm1_group = VGroup(norm1_box, norm1_text)
        norm1_group.next_to(mha_group, DOWN, buff=0.3)

        # Feed Forward
        ff_box = Rectangle(height=box_height, width=box_width, color=RED, fill_opacity=0.3)
        ff_text = Text("Feed Forward Network", font_size=18)
        ff_group = VGroup(ff_box, ff_text)
        ff_group.next_to(norm1_group, DOWN, buff=0.3)

        # Add & Norm 2
        norm2_box = Rectangle(height=box_height, width=box_width, color=ORANGE, fill_opacity=0.3)
        norm2_text = Text("Add & Normalize", font_size=18)
        norm2_group = VGroup(norm2_box, norm2_text)
        norm2_group.next_to(ff_group, DOWN, buff=0.3)

        # Arrows
        arrow1 = Arrow(input_group.get_bottom(), pos_group.get_top(), buff=0.1, color=WHITE)
        arrow2 = Arrow(pos_group.get_bottom(), mha_group.get_top(), buff=0.1, color=WHITE)
        arrow3 = Arrow(mha_group.get_bottom(), norm1_group.get_top(), buff=0.1, color=WHITE)
        arrow4 = Arrow(norm1_group.get_bottom(), ff_group.get_top(), buff=0.1, color=WHITE)
        arrow5 = Arrow(ff_group.get_bottom(), norm2_group.get_top(), buff=0.1, color=WHITE)

        # Animate everything
        self.play(Create(input_group))
        self.play(Create(arrow1), Create(pos_group))
        self.play(Create(arrow2), Create(mha_group))
        self.play(Create(arrow3), Create(norm1_group))
        self.play(Create(arrow4), Create(ff_group))
        self.play(Create(arrow5), Create(norm2_group))

        # Add matrix dimensions annotations
        self.wait()
        dim_text = Text("All operations preserve shape: (seq_len × d_model)",
                       font_size=16, color=YELLOW)
        dim_text.to_edge(DOWN)
        self.play(Write(dim_text))
        self.wait()


class AttentionMechanism(Scene):
    def construct(self):
        """Detailed visualization of attention mechanism with actual matrix multiplication"""
        title = Text("Attention Mechanism: Matrix Operations", font_size=40, color=BLUE)
        self.play(Write(title))
        self.wait()
        self.play(title.animate.scale(0.7).to_edge(UP))

        # Step 1: Show Q and K^T
        q_matrix = Matrix(
            [["1", "2"],
             ["3", "4"]],
            left_bracket="[",
            right_bracket="]"
        ).scale(0.7)

        kt_matrix = Matrix(
            [["1", "3"],
             ["2", "4"]],
            left_bracket="[",
            right_bracket="]"
        ).scale(0.7)

        q_label = Text("Q", font_size=24, color=BLUE)
        kt_label = Text("Kᵀ", font_size=24, color=GREEN)

        q_group = VGroup(q_label, q_matrix).arrange(DOWN)
        kt_group = VGroup(kt_label, kt_matrix).arrange(DOWN)

        q_group.shift(LEFT * 3 + UP * 0.5)
        kt_group.shift(RIGHT * 1 + UP * 0.5)

        times = MathTex(r"\times", font_size=48)
        times.move_to((q_group.get_right() + kt_group.get_left()) / 2)

        self.play(Create(q_group), Write(times), Create(kt_group))
        self.wait()

        # Step 2: Show result of Q·K^T
        equals = MathTex("=", font_size=48)
        equals.next_to(kt_group, RIGHT)

        qkt_matrix = Matrix(
            [["5", "11"],
             ["11", "25"]],
            left_bracket="[",
            right_bracket="]"
        ).scale(0.7)
        qkt_matrix.next_to(equals, RIGHT)

        self.play(Write(equals), Create(qkt_matrix))
        self.wait()

        # Step 3: Scale by sqrt(d_k)
        self.play(
            FadeOut(q_group),
            FadeOut(kt_group),
            FadeOut(times),
            qkt_matrix.animate.shift(LEFT * 4 + DOWN * 1),
            equals.animate.shift(LEFT * 4 + DOWN * 1)
        )

        scale_text = Text("÷ √d_k (here √2 ≈ 1.41)", font_size=20, color=YELLOW)
        scale_text.next_to(qkt_matrix, DOWN)
        self.play(Write(scale_text))

        # Step 4: Apply softmax
        self.wait()
        softmax_text = Text("Apply Softmax (row-wise)", font_size=24, color=ORANGE)
        softmax_text.shift(DOWN * 0.5)
        self.play(Write(softmax_text))

        arrow = Arrow(qkt_matrix.get_bottom(), qkt_matrix.get_bottom() + DOWN * 1.5, color=WHITE)
        self.play(Create(arrow))

        attention_matrix = Matrix(
            [["0.27", "0.73"],
             ["0.27", "0.73"]],
            left_bracket="[",
            right_bracket="]"
        ).scale(0.7)
        attention_matrix.next_to(arrow, DOWN)

        attn_label = Text("Attention Weights", font_size=20, color=PURPLE)
        attn_label.next_to(attention_matrix, DOWN)

        self.play(Create(attention_matrix), Write(attn_label))
        self.wait(2)


class MultiHeadAttention(Scene):
    def construct(self):
        """Visualize multi-head attention"""
        title = Text("Multi-Head Attention", font_size=40, color=BLUE)
        self.play(Write(title))
        self.wait()
        self.play(title.animate.scale(0.7).to_edge(UP))

        # Show input
        input_label = Text("Input", font_size=24, color=WHITE)
        input_label.shift(UP * 2)

        input_matrix = Matrix(
            [["x₁"], ["x₂"], ["x₃"]],
            left_bracket="[",
            right_bracket="]"
        ).scale(0.6)
        input_matrix.next_to(input_label, DOWN)

        self.play(Write(input_label), Create(input_matrix))

        # Show multiple heads
        num_heads = 4
        head_colors = [BLUE, GREEN, RED, YELLOW]
        head_groups = []

        for i in range(num_heads):
            head_box = Rectangle(
                height=1.5,
                width=1.2,
                color=head_colors[i],
                fill_opacity=0.3
            )
            head_text = Text(f"Head {i+1}", font_size=14)
            head_group = VGroup(head_box, head_text)

            # Position heads in a row
            x_pos = -4.5 + i * 2.5
            head_group.move_to([x_pos, 0, 0])
            head_groups.append(head_group)

            # Arrow from input to head
            arrow = Arrow(
                input_matrix.get_bottom(),
                head_group.get_top(),
                color=head_colors[i],
                buff=0.1
            )

            self.play(Create(arrow), Create(head_group), run_time=0.5)

        self.wait()

        # Concatenate outputs
        concat_label = Text("Concatenate", font_size=20, color=ORANGE)
        concat_label.shift(DOWN * 2)

        concat_arrows = []
        for head_group in head_groups:
            arrow = Arrow(
                head_group.get_bottom(),
                concat_label.get_top(),
                color=WHITE,
                buff=0.1
            )
            concat_arrows.append(arrow)

        self.play(*[Create(arrow) for arrow in concat_arrows])
        self.play(Write(concat_label))

        # Final output
        output_box = Rectangle(height=0.8, width=4, color=PURPLE, fill_opacity=0.3)
        output_text = Text("Linear Projection → Output", font_size=16)
        output_group = VGroup(output_box, output_text)
        output_group.shift(DOWN * 3)

        final_arrow = Arrow(concat_label.get_bottom(), output_group.get_top(), buff=0.1)
        self.play(Create(final_arrow), Create(output_group))
        self.wait(2)


class TransformerComplete(Scene):
    def construct(self):
        """Complete transformer with encoder and decoder"""
        title = Text("Complete Transformer Architecture", font_size=36, color=BLUE)
        self.play(Write(title))
        self.wait()
        self.play(title.animate.scale(0.6).to_edge(UP))

        # Encoder side
        encoder_title = Text("Encoder", font_size=24, color=GREEN)
        encoder_title.shift(LEFT * 3.5 + UP * 2.5)

        # Decoder side
        decoder_title = Text("Decoder", font_size=24, color=RED)
        decoder_title.shift(RIGHT * 3.5 + UP * 2.5)

        self.play(Write(encoder_title), Write(decoder_title))

        # Create encoder blocks
        encoder_blocks = self.create_transformer_block(LEFT * 3.5, GREEN)
        decoder_blocks = self.create_transformer_block(RIGHT * 3.5, RED)

        self.play(Create(encoder_blocks), Create(decoder_blocks))

        # Cross attention arrow
        cross_attn_arrow = Arrow(
            encoder_blocks.get_right(),
            decoder_blocks.get_left(),
            color=YELLOW,
            buff=0.2
        )
        cross_attn_label = Text("Cross\nAttention", font_size=12, color=YELLOW)
        cross_attn_label.next_to(cross_attn_arrow, UP)

        self.play(Create(cross_attn_arrow), Write(cross_attn_label))

        # Add dimension labels
        self.wait()
        info = Text(
            "Encoder: processes input sequence\n"
            "Decoder: generates output sequence\n"
            "Cross-Attention: decoder attends to encoder output",
            font_size=14,
            color=YELLOW
        )
        info.to_edge(DOWN)
        self.play(Write(info))
        self.wait(2)

    def create_transformer_block(self, position, color):
        """Create a transformer encoder/decoder block"""
        box1 = Rectangle(height=0.5, width=2, color=color, fill_opacity=0.2)
        text1 = Text("Self-Attention", font_size=12)
        layer1 = VGroup(box1, text1)

        box2 = Rectangle(height=0.5, width=2, color=color, fill_opacity=0.2)
        text2 = Text("Feed Forward", font_size=12)
        layer2 = VGroup(box2, text2)
        layer2.next_to(layer1, DOWN, buff=0.3)

        block = VGroup(layer1, layer2)
        block.move_to(position)

        return block
