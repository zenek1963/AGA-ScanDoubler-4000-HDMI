// Active window: 720x576 RGB888. Addresses are 16-bit words, not SDRAM bank/row commands.
// Progressive readback uses field_odd = y[0], field_line = y >> 1.
module pal_weave_layout (
    input  wire page, field_odd,
    input  wire [8:0] field_line, column_pair,
    output wire valid,
    output wire [21:0] first_word,
    input  wire [23:0] pixel0, pixel1,
    output wire [15:0] word0, word1, word2
);
    localparam integer WORDS_PER_ROW = 1080;
    localparam integer WORDS_PER_PAGE = 622080;
    wire [9:0] row = {field_line, field_odd};
    assign valid = field_line < 288 && column_pair < 360;
    assign first_word = (page ? WORDS_PER_PAGE : 0) + row * WORDS_PER_ROW + column_pair * 3;
    assign {word0, word1, word2} = {pixel0, pixel1};
endmodule
