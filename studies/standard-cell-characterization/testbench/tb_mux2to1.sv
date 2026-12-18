// Supplementary reconstructed exhaustive functional stimulus.
module tb_mux2to1;
    timeunit 1ns;
    timeprecision 1ps;
    logic a, b, sel, y;
    mux2to1 dut(.a(a), .b(b), .sel(sel), .y(y));
    initial begin
`ifdef ANNOTATION
        $sdf_annotate(`SDF_FILE, dut, , `LOG_FILE, "MAXIMUM");
`endif
        $dumpfile("wave.vcd");
        $dumpvars(0, tb_mux2to1);
        for (int vector = 0; vector < 8; vector++) begin
            {a, b, sel} = vector[2:0];
            #10;
            if (y !== (sel ? b : a)) $fatal(1, "Functional mismatch at vector %0d", vector);
        end
        $finish;
    end
endmodule
