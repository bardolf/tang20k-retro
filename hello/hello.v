// Hello world pro Tang Nano 20K: bezici svetlo (Knight Rider) na 6 LEDkach.
module top (
    input  wire       clk,      // 27 MHz krystal
    output wire [5:0] leds      // LEDky sviti pri log. 0
);
    reg [21:0] cnt = 0;         // ~0,15 s na krok
    reg [5:0]  pos = 6'b000001;
    reg        dir = 0;         // 0 = doleva, 1 = doprava
    always @(posedge clk) begin
        cnt <= cnt + 1'b1;
        if (cnt == 0) begin
            if (!dir) begin
                pos <= pos << 1;
                if (pos[4]) dir <= 1;
            end else begin
                pos <= pos >> 1;
                if (pos[1]) dir <= 0;
            end
        end
    end
    assign leds = ~pos;
endmodule
