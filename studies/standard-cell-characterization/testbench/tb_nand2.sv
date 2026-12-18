// Supplementary reconstructed exhaustive functional stimulus.
module tb_nand2;
    timeunit 1ns;
    timeprecision 1ps;
    logic a, b, y;
    nand2 dut(.a(a), .b(b), .y(y));
    initial begin
`ifdef ANNOTATION
        $sdf_annotate(`SDF_FILE, dut, , `LOG_FILE, "MAXIMUM");
`endif
        $dumpfile("wave.vcd");
        $dumpvars(0, tb_nand2);
        for (int vector = 0; vector < 4; vector++) begin
            {a, b} = vector[1:0];
            #10;
            if (y !== (~(a & b))) $fatal(1, "Functional mismatch at vector %0d", vector);
        end
        $finish;
    end
endmodule
