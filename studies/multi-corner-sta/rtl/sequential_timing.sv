// Transcribed supporting RTL from the collaborative engineering report.
module sequential_timing (
  input logic clk,
  input logic [3:0] A,
  input logic [3:0] B,
  input logic [1:0] S,
  output logic [3:0] Y);
  logic [3:0] input_logic, data_r, alu_result, result_r;
  logic [1:0] sel_r;
  /* Input-to-register combinational logic */
  always_comb begin
   case (S)
     2'b00: input_logic = A + B;
     2'b01: input_logic = A ^ B;
     2'b10: input_logic = A & B;
     2'b11: input_logic = A | B;
     default: input_logic = 4'd0;
   endcase
  end
  /* First register stage */
  always_ff @(posedge clk) begin
   data_r <= input_logic;
   sel_r <= S;
  end
  /* Register-to-register combinational logic */
  always_comb begin
   case (sel_r)
     2'b00: alu_result = data_r + 4'd1;
     2'b01: alu_result = data_r - 4'd1;
     2'b10: alu_result = data_r ^ 4'b1010;
     2'b11: alu_result = {data_r[2:0], data_r[3]};
     default: alu_result = 4'd0;
   endcase
  end
  /* Second register stage */
  always_ff @(posedge clk) begin
   result_r <= alu_result;
  end
  /* Register-to-output combinational logic */
  assign Y = result_r + 4'd3;
endmodule
