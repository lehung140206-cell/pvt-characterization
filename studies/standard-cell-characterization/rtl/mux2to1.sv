// Reconstructed from the documented Boolean function.
module mux2to1(input logic a, b, sel, output logic y);
    assign y = sel ? b : a;
endmodule
