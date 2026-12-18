// Supplementary reconstructed exhaustive functional stimulus.
module tb_not1;
    timeunit 1ns;
    timeprecision 1ps;
    logic a, y;
    not1 dut(.a(a), .y(y));
    initial begin
`ifdef ANNOTATION
        $sdf_annotate(`SDF_FILE, dut, , `LOG_FILE, "MAXIMUM");
`endif
        $dumpfile("wave.vcd");
        $dumpvars(0, tb_not1);
        for (int vector = 0; vector < 2; vector++) begin
            a = vector[0:0];
            #10;
            if (y !== (~a)) $fatal(1, "Functional mismatch at vector %0d", vector);
        end
        $finish;
    end
endmodule
