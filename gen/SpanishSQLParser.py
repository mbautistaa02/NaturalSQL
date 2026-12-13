# Generated from /Users/luisa/Documents/UNAL/lenguajes/11/NaturalSQL/grammar/SpanishSQLParser.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,134,502,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,
        7,6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,
        13,2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,
        20,7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,
        26,1,0,1,0,1,0,1,0,3,0,59,8,0,1,1,1,1,3,1,63,8,1,1,1,1,1,3,1,67,
        8,1,1,1,3,1,70,8,1,1,1,5,1,73,8,1,10,1,12,1,76,9,1,1,1,3,1,79,8,
        1,1,1,3,1,82,8,1,1,1,3,1,85,8,1,1,1,1,1,1,2,1,2,3,2,91,8,2,1,2,3,
        2,94,8,2,1,2,1,2,3,2,98,8,2,1,2,1,2,1,2,5,2,103,8,2,10,2,12,2,106,
        9,2,1,2,1,2,1,2,1,2,3,2,112,8,2,1,2,3,2,115,8,2,1,2,1,2,1,2,1,2,
        1,2,1,2,1,2,5,2,124,8,2,10,2,12,2,127,9,2,3,2,129,8,2,1,2,1,2,1,
        2,1,2,3,2,135,8,2,1,2,3,2,138,8,2,1,2,1,2,3,2,142,8,2,1,2,1,2,1,
        2,1,2,5,2,148,8,2,10,2,12,2,151,9,2,1,2,1,2,3,2,155,8,2,1,3,1,3,
        1,3,1,3,1,3,1,3,5,3,163,8,3,10,3,12,3,166,9,3,1,3,1,3,1,3,1,3,1,
        3,3,3,173,8,3,1,3,1,3,1,3,3,3,178,8,3,1,3,1,3,1,3,1,3,1,3,1,3,3,
        3,186,8,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,5,3,195,8,3,10,3,12,3,198,
        9,3,1,3,1,3,3,3,202,8,3,1,4,1,4,1,4,1,4,1,4,1,4,1,4,3,4,211,8,4,
        1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,3,4,226,8,4,
        1,4,1,4,3,4,230,8,4,1,5,1,5,1,5,1,5,1,6,1,6,1,6,1,6,1,6,1,6,1,6,
        3,6,243,8,6,3,6,245,8,6,1,6,1,6,3,6,249,8,6,1,7,1,7,1,7,1,7,3,7,
        255,8,7,3,7,257,8,7,1,7,1,7,1,8,1,8,1,9,1,9,1,10,1,10,1,11,1,11,
        1,11,3,11,270,8,11,1,12,1,12,1,12,3,12,275,8,12,1,13,1,13,3,13,279,
        8,13,1,14,3,14,282,8,14,1,14,3,14,285,8,14,1,14,1,14,1,14,3,14,290,
        8,14,1,14,3,14,293,8,14,1,14,1,14,1,15,1,15,1,15,3,15,300,8,15,1,
        16,1,16,1,16,5,16,305,8,16,10,16,12,16,308,9,16,1,17,1,17,1,17,1,
        17,1,18,1,18,1,18,1,18,5,18,318,8,18,10,18,12,18,321,9,18,1,19,1,
        19,3,19,325,8,19,1,19,3,19,328,8,19,1,19,1,19,1,19,3,19,333,8,19,
        1,19,1,19,3,19,337,8,19,1,19,1,19,3,19,341,8,19,1,19,3,19,344,8,
        19,1,19,1,19,3,19,348,8,19,1,19,1,19,1,19,3,19,353,8,19,1,19,1,19,
        3,19,357,8,19,3,19,359,8,19,1,20,1,20,4,20,363,8,20,11,20,12,20,
        364,3,20,367,8,20,1,21,3,21,370,8,21,1,21,3,21,373,8,21,1,21,1,21,
        1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,
        1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,
        3,21,403,8,21,1,21,1,21,1,21,1,21,1,21,3,21,410,8,21,1,21,1,21,1,
        21,1,21,1,21,1,21,3,21,418,8,21,1,21,1,21,1,21,1,21,1,21,1,21,1,
        21,1,21,1,21,1,21,1,21,1,21,1,21,3,21,433,8,21,1,22,1,22,1,22,1,
        22,3,22,439,8,22,1,22,1,22,3,22,443,8,22,1,22,1,22,3,22,447,8,22,
        1,22,1,22,3,22,451,8,22,1,22,1,22,3,22,455,8,22,1,22,1,22,3,22,459,
        8,22,1,22,1,22,3,22,463,8,22,1,22,1,22,3,22,467,8,22,1,22,1,22,1,
        22,1,22,1,22,1,22,1,22,1,22,1,22,3,22,478,8,22,1,23,1,23,1,23,3,
        23,483,8,23,1,24,1,24,3,24,487,8,24,1,24,1,24,1,25,1,25,3,25,493,
        8,25,1,25,1,25,3,25,497,8,25,1,26,1,26,1,26,1,26,0,0,27,0,2,4,6,
        8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,
        52,0,36,1,0,54,55,1,0,13,24,1,0,64,66,2,0,53,53,69,69,1,0,43,44,
        2,0,74,74,128,128,2,0,25,28,39,42,3,0,48,49,52,52,69,69,1,0,39,42,
        1,0,58,59,1,0,48,52,1,0,29,38,1,0,95,96,1,0,46,47,1,0,1,12,1,0,56,
        61,4,0,45,45,106,111,118,118,132,132,1,0,116,118,1,0,106,110,2,0,
        67,69,95,96,1,0,74,75,2,0,69,69,74,74,1,0,62,63,1,0,102,105,2,0,
        65,65,69,69,3,0,77,77,97,99,132,132,2,0,62,62,93,93,2,0,65,65,94,
        94,1,0,79,80,2,0,65,65,67,67,2,0,62,62,67,67,1,0,82,83,2,0,62,62,
        65,65,1,0,91,92,1,0,111,113,1,0,114,115,583,0,58,1,0,0,0,2,60,1,
        0,0,0,4,154,1,0,0,0,6,201,1,0,0,0,8,229,1,0,0,0,10,231,1,0,0,0,12,
        248,1,0,0,0,14,250,1,0,0,0,16,260,1,0,0,0,18,262,1,0,0,0,20,264,
        1,0,0,0,22,266,1,0,0,0,24,271,1,0,0,0,26,278,1,0,0,0,28,281,1,0,
        0,0,30,299,1,0,0,0,32,301,1,0,0,0,34,309,1,0,0,0,36,313,1,0,0,0,
        38,358,1,0,0,0,40,366,1,0,0,0,42,369,1,0,0,0,44,477,1,0,0,0,46,482,
        1,0,0,0,48,484,1,0,0,0,50,490,1,0,0,0,52,498,1,0,0,0,54,59,3,2,1,
        0,55,59,3,4,2,0,56,59,3,6,3,0,57,59,3,8,4,0,58,54,1,0,0,0,58,55,
        1,0,0,0,58,56,1,0,0,0,58,57,1,0,0,0,59,1,1,0,0,0,60,62,3,16,8,0,
        61,63,7,0,0,0,62,61,1,0,0,0,62,63,1,0,0,0,63,64,1,0,0,0,64,66,3,
        28,14,0,65,67,5,77,0,0,66,65,1,0,0,0,66,67,1,0,0,0,67,69,1,0,0,0,
        68,70,3,36,18,0,69,68,1,0,0,0,69,70,1,0,0,0,70,74,1,0,0,0,71,73,
        3,38,19,0,72,71,1,0,0,0,73,76,1,0,0,0,74,72,1,0,0,0,74,75,1,0,0,
        0,75,78,1,0,0,0,76,74,1,0,0,0,77,79,3,48,24,0,78,77,1,0,0,0,78,79,
        1,0,0,0,79,81,1,0,0,0,80,82,3,50,25,0,81,80,1,0,0,0,81,82,1,0,0,
        0,82,84,1,0,0,0,83,85,3,52,26,0,84,83,1,0,0,0,84,85,1,0,0,0,85,86,
        1,0,0,0,86,87,5,0,0,1,87,3,1,0,0,0,88,90,7,1,0,0,89,91,7,2,0,0,90,
        89,1,0,0,0,90,91,1,0,0,0,91,93,1,0,0,0,92,94,3,18,9,0,93,92,1,0,
        0,0,93,94,1,0,0,0,94,95,1,0,0,0,95,97,3,22,11,0,96,98,7,3,0,0,97,
        96,1,0,0,0,97,98,1,0,0,0,98,99,1,0,0,0,99,104,3,14,7,0,100,101,5,
        128,0,0,101,103,3,14,7,0,102,100,1,0,0,0,103,106,1,0,0,0,104,102,
        1,0,0,0,104,105,1,0,0,0,105,107,1,0,0,0,106,104,1,0,0,0,107,108,
        5,0,0,1,108,155,1,0,0,0,109,111,7,1,0,0,110,112,7,2,0,0,111,110,
        1,0,0,0,111,112,1,0,0,0,112,114,1,0,0,0,113,115,3,18,9,0,114,113,
        1,0,0,0,114,115,1,0,0,0,115,116,1,0,0,0,116,117,3,22,11,0,117,118,
        7,4,0,0,118,128,3,40,20,0,119,120,5,69,0,0,120,125,3,12,6,0,121,
        122,7,5,0,0,122,124,3,12,6,0,123,121,1,0,0,0,124,127,1,0,0,0,125,
        123,1,0,0,0,125,126,1,0,0,0,126,129,1,0,0,0,127,125,1,0,0,0,128,
        119,1,0,0,0,128,129,1,0,0,0,129,130,1,0,0,0,130,131,5,0,0,1,131,
        155,1,0,0,0,132,134,7,1,0,0,133,135,7,2,0,0,134,133,1,0,0,0,134,
        135,1,0,0,0,135,137,1,0,0,0,136,138,3,18,9,0,137,136,1,0,0,0,137,
        138,1,0,0,0,138,139,1,0,0,0,139,141,3,22,11,0,140,142,5,69,0,0,141,
        140,1,0,0,0,141,142,1,0,0,0,142,143,1,0,0,0,143,144,5,45,0,0,144,
        149,3,40,20,0,145,146,7,5,0,0,146,148,3,12,6,0,147,145,1,0,0,0,148,
        151,1,0,0,0,149,147,1,0,0,0,149,150,1,0,0,0,150,152,1,0,0,0,151,
        149,1,0,0,0,152,153,5,0,0,1,153,155,1,0,0,0,154,88,1,0,0,0,154,109,
        1,0,0,0,154,132,1,0,0,0,155,5,1,0,0,0,156,157,7,6,0,0,157,158,3,
        22,11,0,158,159,7,7,0,0,159,164,3,14,7,0,160,161,5,128,0,0,161,163,
        3,14,7,0,162,160,1,0,0,0,163,166,1,0,0,0,164,162,1,0,0,0,164,165,
        1,0,0,0,165,167,1,0,0,0,166,164,1,0,0,0,167,168,3,36,18,0,168,169,
        5,0,0,1,169,202,1,0,0,0,170,172,7,8,0,0,171,173,7,9,0,0,172,171,
        1,0,0,0,172,173,1,0,0,0,173,174,1,0,0,0,174,175,3,10,5,0,175,177,
        5,66,0,0,176,178,3,18,9,0,177,176,1,0,0,0,177,178,1,0,0,0,178,179,
        1,0,0,0,179,180,3,22,11,0,180,181,3,40,20,0,181,182,5,0,0,1,182,
        202,1,0,0,0,183,185,7,6,0,0,184,186,3,18,9,0,185,184,1,0,0,0,185,
        186,1,0,0,0,186,187,1,0,0,0,187,188,3,22,11,0,188,189,7,4,0,0,189,
        190,3,40,20,0,190,191,7,10,0,0,191,196,3,14,7,0,192,193,5,128,0,
        0,193,195,3,14,7,0,194,192,1,0,0,0,195,198,1,0,0,0,196,194,1,0,0,
        0,196,197,1,0,0,0,197,199,1,0,0,0,198,196,1,0,0,0,199,200,5,0,0,
        1,200,202,1,0,0,0,201,156,1,0,0,0,201,170,1,0,0,0,201,183,1,0,0,
        0,202,7,1,0,0,0,203,204,7,11,0,0,204,205,3,22,11,0,205,206,3,36,
        18,0,206,207,5,0,0,1,207,230,1,0,0,0,208,210,7,11,0,0,209,211,3,
        18,9,0,210,209,1,0,0,0,210,211,1,0,0,0,211,212,1,0,0,0,212,225,3,
        22,11,0,213,214,7,12,0,0,214,215,3,24,12,0,215,216,7,13,0,0,216,
        217,3,40,20,0,217,226,1,0,0,0,218,219,7,4,0,0,219,226,3,40,20,0,
        220,221,5,69,0,0,221,222,5,45,0,0,222,226,3,40,20,0,223,224,5,45,
        0,0,224,226,3,40,20,0,225,213,1,0,0,0,225,218,1,0,0,0,225,220,1,
        0,0,0,225,223,1,0,0,0,226,227,1,0,0,0,227,228,5,0,0,1,228,230,1,
        0,0,0,229,203,1,0,0,0,229,208,1,0,0,0,230,9,1,0,0,0,231,232,3,24,
        12,0,232,233,5,65,0,0,233,234,3,46,23,0,234,11,1,0,0,0,235,236,3,
        46,23,0,236,237,3,24,12,0,237,249,1,0,0,0,238,244,3,24,12,0,239,
        245,5,122,0,0,240,242,5,81,0,0,241,243,5,65,0,0,242,241,1,0,0,0,
        242,243,1,0,0,0,243,245,1,0,0,0,244,239,1,0,0,0,244,240,1,0,0,0,
        245,246,1,0,0,0,246,247,3,46,23,0,247,249,1,0,0,0,248,235,1,0,0,
        0,248,238,1,0,0,0,249,13,1,0,0,0,250,256,3,24,12,0,251,257,5,122,
        0,0,252,254,5,81,0,0,253,255,5,65,0,0,254,253,1,0,0,0,254,255,1,
        0,0,0,255,257,1,0,0,0,256,251,1,0,0,0,256,252,1,0,0,0,257,258,1,
        0,0,0,258,259,3,46,23,0,259,15,1,0,0,0,260,261,7,14,0,0,261,17,1,
        0,0,0,262,263,7,15,0,0,263,19,1,0,0,0,264,265,7,16,0,0,265,21,1,
        0,0,0,266,269,3,20,10,0,267,268,5,62,0,0,268,270,3,20,10,0,269,267,
        1,0,0,0,269,270,1,0,0,0,270,23,1,0,0,0,271,274,3,20,10,0,272,273,
        5,62,0,0,273,275,3,20,10,0,274,272,1,0,0,0,274,275,1,0,0,0,275,25,
        1,0,0,0,276,279,3,24,12,0,277,279,3,34,17,0,278,276,1,0,0,0,278,
        277,1,0,0,0,279,27,1,0,0,0,280,282,3,18,9,0,281,280,1,0,0,0,281,
        282,1,0,0,0,282,284,1,0,0,0,283,285,3,30,15,0,284,283,1,0,0,0,284,
        285,1,0,0,0,285,289,1,0,0,0,286,287,3,32,16,0,287,288,5,62,0,0,288,
        290,1,0,0,0,289,286,1,0,0,0,289,290,1,0,0,0,290,292,1,0,0,0,291,
        293,3,18,9,0,292,291,1,0,0,0,292,293,1,0,0,0,293,294,1,0,0,0,294,
        295,3,22,11,0,295,29,1,0,0,0,296,297,7,17,0,0,297,300,5,130,0,0,
        298,300,5,130,0,0,299,296,1,0,0,0,299,298,1,0,0,0,300,31,1,0,0,0,
        301,306,3,26,13,0,302,303,5,74,0,0,303,305,3,26,13,0,304,302,1,0,
        0,0,305,308,1,0,0,0,306,304,1,0,0,0,306,307,1,0,0,0,307,33,1,0,0,
        0,308,306,1,0,0,0,309,310,7,18,0,0,310,311,5,62,0,0,311,312,3,24,
        12,0,312,35,1,0,0,0,313,314,7,19,0,0,314,319,3,42,21,0,315,316,7,
        20,0,0,316,318,3,42,21,0,317,315,1,0,0,0,318,321,1,0,0,0,319,317,
        1,0,0,0,319,320,1,0,0,0,320,37,1,0,0,0,321,319,1,0,0,0,322,324,7,
        21,0,0,323,325,5,78,0,0,324,323,1,0,0,0,324,325,1,0,0,0,325,327,
        1,0,0,0,326,328,3,18,9,0,327,326,1,0,0,0,327,328,1,0,0,0,328,329,
        1,0,0,0,329,359,3,22,11,0,330,332,7,22,0,0,331,333,3,18,9,0,332,
        331,1,0,0,0,332,333,1,0,0,0,333,334,1,0,0,0,334,336,3,22,11,0,335,
        337,3,40,20,0,336,335,1,0,0,0,336,337,1,0,0,0,337,359,1,0,0,0,338,
        340,7,23,0,0,339,341,7,24,0,0,340,339,1,0,0,0,340,341,1,0,0,0,341,
        343,1,0,0,0,342,344,3,18,9,0,343,342,1,0,0,0,343,344,1,0,0,0,344,
        345,1,0,0,0,345,347,3,22,11,0,346,348,3,40,20,0,347,346,1,0,0,0,
        347,348,1,0,0,0,348,359,1,0,0,0,349,350,5,132,0,0,350,352,5,71,0,
        0,351,353,3,18,9,0,352,351,1,0,0,0,352,353,1,0,0,0,353,354,1,0,0,
        0,354,356,3,22,11,0,355,357,3,40,20,0,356,355,1,0,0,0,356,357,1,
        0,0,0,357,359,1,0,0,0,358,322,1,0,0,0,358,330,1,0,0,0,358,338,1,
        0,0,0,358,349,1,0,0,0,359,39,1,0,0,0,360,367,5,131,0,0,361,363,5,
        132,0,0,362,361,1,0,0,0,363,364,1,0,0,0,364,362,1,0,0,0,364,365,
        1,0,0,0,365,367,1,0,0,0,366,360,1,0,0,0,366,362,1,0,0,0,367,41,1,
        0,0,0,368,370,5,76,0,0,369,368,1,0,0,0,369,370,1,0,0,0,370,372,1,
        0,0,0,371,373,7,25,0,0,372,371,1,0,0,0,372,373,1,0,0,0,373,432,1,
        0,0,0,374,375,3,26,13,0,375,376,3,44,22,0,376,377,3,46,23,0,377,
        433,1,0,0,0,378,379,3,44,22,0,379,380,3,46,23,0,380,381,3,24,12,
        0,381,433,1,0,0,0,382,383,3,26,13,0,383,384,5,90,0,0,384,385,3,46,
        23,0,385,386,5,74,0,0,386,387,3,46,23,0,387,433,1,0,0,0,388,389,
        5,90,0,0,389,390,3,46,23,0,390,391,5,74,0,0,391,392,3,46,23,0,392,
        393,3,24,12,0,393,433,1,0,0,0,394,395,3,26,13,0,395,396,7,26,0,0,
        396,397,3,46,23,0,397,398,7,27,0,0,398,399,3,46,23,0,399,433,1,0,
        0,0,400,402,3,24,12,0,401,403,5,67,0,0,402,401,1,0,0,0,402,403,1,
        0,0,0,403,404,1,0,0,0,404,405,5,87,0,0,405,406,5,131,0,0,406,433,
        1,0,0,0,407,409,3,24,12,0,408,410,5,67,0,0,409,408,1,0,0,0,409,410,
        1,0,0,0,410,411,1,0,0,0,411,412,5,88,0,0,412,413,5,69,0,0,413,414,
        5,131,0,0,414,433,1,0,0,0,415,417,3,24,12,0,416,418,5,67,0,0,417,
        416,1,0,0,0,417,418,1,0,0,0,418,419,1,0,0,0,419,420,5,89,0,0,420,
        421,5,69,0,0,421,422,5,131,0,0,422,433,1,0,0,0,423,424,3,24,12,0,
        424,425,5,86,0,0,425,426,5,131,0,0,426,433,1,0,0,0,427,428,5,130,
        0,0,428,433,3,24,12,0,429,430,3,24,12,0,430,431,5,130,0,0,431,433,
        1,0,0,0,432,374,1,0,0,0,432,378,1,0,0,0,432,382,1,0,0,0,432,388,
        1,0,0,0,432,394,1,0,0,0,432,400,1,0,0,0,432,407,1,0,0,0,432,415,
        1,0,0,0,432,423,1,0,0,0,432,427,1,0,0,0,432,429,1,0,0,0,433,43,1,
        0,0,0,434,435,7,28,0,0,435,436,5,75,0,0,436,438,5,81,0,0,437,439,
        7,29,0,0,438,437,1,0,0,0,438,439,1,0,0,0,439,478,1,0,0,0,440,442,
        5,79,0,0,441,443,7,29,0,0,442,441,1,0,0,0,442,443,1,0,0,0,443,478,
        1,0,0,0,444,446,5,80,0,0,445,447,7,29,0,0,446,445,1,0,0,0,446,447,
        1,0,0,0,447,478,1,0,0,0,448,450,5,84,0,0,449,451,7,30,0,0,450,449,
        1,0,0,0,450,451,1,0,0,0,451,478,1,0,0,0,452,454,5,85,0,0,453,455,
        7,30,0,0,454,453,1,0,0,0,454,455,1,0,0,0,455,478,1,0,0,0,456,458,
        5,81,0,0,457,459,5,65,0,0,458,457,1,0,0,0,458,459,1,0,0,0,459,478,
        1,0,0,0,460,462,7,31,0,0,461,463,7,32,0,0,462,461,1,0,0,0,462,463,
        1,0,0,0,463,478,1,0,0,0,464,466,7,33,0,0,465,467,5,62,0,0,466,465,
        1,0,0,0,466,467,1,0,0,0,467,478,1,0,0,0,468,478,5,93,0,0,469,478,
        5,94,0,0,470,478,5,66,0,0,471,478,5,119,0,0,472,478,5,120,0,0,473,
        478,5,121,0,0,474,478,5,122,0,0,475,478,5,123,0,0,476,478,5,124,
        0,0,477,434,1,0,0,0,477,440,1,0,0,0,477,444,1,0,0,0,477,448,1,0,
        0,0,477,452,1,0,0,0,477,456,1,0,0,0,477,460,1,0,0,0,477,464,1,0,
        0,0,477,468,1,0,0,0,477,469,1,0,0,0,477,470,1,0,0,0,477,471,1,0,
        0,0,477,472,1,0,0,0,477,473,1,0,0,0,477,474,1,0,0,0,477,475,1,0,
        0,0,477,476,1,0,0,0,478,45,1,0,0,0,479,483,5,130,0,0,480,483,5,131,
        0,0,481,483,3,20,10,0,482,479,1,0,0,0,482,480,1,0,0,0,482,481,1,
        0,0,0,483,47,1,0,0,0,484,486,5,71,0,0,485,487,3,18,9,0,486,485,1,
        0,0,0,486,487,1,0,0,0,487,488,1,0,0,0,488,489,3,26,13,0,489,49,1,
        0,0,0,490,492,7,34,0,0,491,493,5,71,0,0,492,491,1,0,0,0,492,493,
        1,0,0,0,493,494,1,0,0,0,494,496,3,26,13,0,495,497,7,35,0,0,496,495,
        1,0,0,0,496,497,1,0,0,0,497,51,1,0,0,0,498,499,7,17,0,0,499,500,
        5,130,0,0,500,53,1,0,0,0,76,58,62,66,69,74,78,81,84,90,93,97,104,
        111,114,125,128,134,137,141,149,154,164,172,177,185,196,201,210,
        225,229,242,244,248,254,256,269,274,278,281,284,289,292,299,306,
        319,324,327,332,336,340,343,347,352,356,358,364,366,369,372,402,
        409,417,432,438,442,446,450,454,458,462,466,477,482,486,492,496
    ]

class SpanishSQLParser ( Parser ):

    grammarFileName = "SpanishSQLParser.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "<INVALID>", "'>='", "'<='", 
                     "<INVALID>", "'='", "'>'", "'<'", "'('", "')'", "'.'", 
                     "','" ]

    symbolicNames = [ "<INVALID>", "MUESTRAME", "SELECCIONA", "MOSTRAR", 
                      "LISTA", "LISTAR", "DAME", "CONSULTA", "CALCULA", 
                      "CUENTA", "CUANTOS", "CUANTAS", "EXPONGA", "INSERTAR", 
                      "INSERTA", "AGREGAR", "AGREGA", "A\u0001ADIR", "A\u0001ADE", 
                      "REGISTRAR", "REGISTRA", "GUARDAR", "GUARDA", "CREAR", 
                      "CREA", "ACTUALIZAR", "ACTUALIZA", "MODIFICAR", "MODIFICA", 
                      "ELIMINAR", "ELIMINA", "BORRAR", "BORRA", "QUITAR", 
                      "QUITA", "RETIRAR", "RETIRA", "SUPRIMIR", "SUPRIME", 
                      "CAMBIAR", "CAMBIA", "PONER", "PONE", "LLAMADO", "LLAMADA", 
                      "NOMBRE", "ES", "SEA", "ESTABLECE", "ESTABLECER", 
                      "ESTABLECIENDO", "PONIENDO", "ASIGNAR", "VALORES", 
                      "TODOS", "TODAS", "EL", "LA", "LOS", "LAS", "UN", 
                      "UNA", "DE", "DEL", "AL", "A", "EN", "QUE", "DONDE", 
                      "CON", "SIN", "POR", "PARA", "CADA", "Y", "O", "NO", 
                      "HAY", "SUS", "MAYOR", "MENOR", "IGUAL", "DISTINTO", 
                      "DIFERENTE", "MAS", "MENOS", "COMO", "CONTIENE", "EMPIEZA", 
                      "TERMINA", "ENTRE", "ANTES", "DESPUES", "DESDE", "HASTA", 
                      "CUYO", "CUYA", "TIENE", "TIENEN", "TENGAN", "ESTA", 
                      "ESTAN", "PERTENECE", "PERTENECEN", "ASOCIADO", "ASOCIADOS", 
                      "PROMEDIO", "SUMA", "MINIMO", "MAXIMO", "CANTIDAD", 
                      "ORDEN", "ORDENADO", "ORDENADOS", "ASCENDENTE", "DESCENDENTE", 
                      "PRIMER", "PRIMEROS", "LIMITE", "GE", "LE", "NE", 
                      "EQ", "GT", "LT", "LPAREN", "RPAREN", "PUNTO", "COMA", 
                      "FECHA", "NUMERO", "CADENA", "ID", "WS", "PUNTUACION" ]

    RULE_consulta = 0
    RULE_consultaSelect = 1
    RULE_consultaInsert = 2
    RULE_consultaUpdate = 3
    RULE_consultaDelete = 4
    RULE_asignacionNatural = 5
    RULE_datoNatural = 6
    RULE_asignacion = 7
    RULE_verboConsulta = 8
    RULE_determinante = 9
    RULE_identificador = 10
    RULE_entidad = 11
    RULE_atributoSimple = 12
    RULE_atributo = 13
    RULE_seleccion = 14
    RULE_limiteInicial = 15
    RULE_proyeccion = 16
    RULE_agregado = 17
    RULE_clausulaDonde = 18
    RULE_clausulaJoin = 19
    RULE_valorNombre = 20
    RULE_condicion = 21
    RULE_operador = 22
    RULE_valor = 23
    RULE_clausulaAgrupacion = 24
    RULE_clausulaOrden = 25
    RULE_clausulaLimite = 26

    ruleNames =  [ "consulta", "consultaSelect", "consultaInsert", "consultaUpdate", 
                   "consultaDelete", "asignacionNatural", "datoNatural", 
                   "asignacion", "verboConsulta", "determinante", "identificador", 
                   "entidad", "atributoSimple", "atributo", "seleccion", 
                   "limiteInicial", "proyeccion", "agregado", "clausulaDonde", 
                   "clausulaJoin", "valorNombre", "condicion", "operador", 
                   "valor", "clausulaAgrupacion", "clausulaOrden", "clausulaLimite" ]

    EOF = Token.EOF
    MUESTRAME=1
    SELECCIONA=2
    MOSTRAR=3
    LISTA=4
    LISTAR=5
    DAME=6
    CONSULTA=7
    CALCULA=8
    CUENTA=9
    CUANTOS=10
    CUANTAS=11
    EXPONGA=12
    INSERTAR=13
    INSERTA=14
    AGREGAR=15
    AGREGA=16
    AÑADIR=17
    AÑADE=18
    REGISTRAR=19
    REGISTRA=20
    GUARDAR=21
    GUARDA=22
    CREAR=23
    CREA=24
    ACTUALIZAR=25
    ACTUALIZA=26
    MODIFICAR=27
    MODIFICA=28
    ELIMINAR=29
    ELIMINA=30
    BORRAR=31
    BORRA=32
    QUITAR=33
    QUITA=34
    RETIRAR=35
    RETIRA=36
    SUPRIMIR=37
    SUPRIME=38
    CAMBIAR=39
    CAMBIA=40
    PONER=41
    PONE=42
    LLAMADO=43
    LLAMADA=44
    NOMBRE=45
    ES=46
    SEA=47
    ESTABLECE=48
    ESTABLECER=49
    ESTABLECIENDO=50
    PONIENDO=51
    ASIGNAR=52
    VALORES=53
    TODOS=54
    TODAS=55
    EL=56
    LA=57
    LOS=58
    LAS=59
    UN=60
    UNA=61
    DE=62
    DEL=63
    AL=64
    A=65
    EN=66
    QUE=67
    DONDE=68
    CON=69
    SIN=70
    POR=71
    PARA=72
    CADA=73
    Y=74
    O=75
    NO=76
    HAY=77
    SUS=78
    MAYOR=79
    MENOR=80
    IGUAL=81
    DISTINTO=82
    DIFERENTE=83
    MAS=84
    MENOS=85
    COMO=86
    CONTIENE=87
    EMPIEZA=88
    TERMINA=89
    ENTRE=90
    ANTES=91
    DESPUES=92
    DESDE=93
    HASTA=94
    CUYO=95
    CUYA=96
    TIENE=97
    TIENEN=98
    TENGAN=99
    ESTA=100
    ESTAN=101
    PERTENECE=102
    PERTENECEN=103
    ASOCIADO=104
    ASOCIADOS=105
    PROMEDIO=106
    SUMA=107
    MINIMO=108
    MAXIMO=109
    CANTIDAD=110
    ORDEN=111
    ORDENADO=112
    ORDENADOS=113
    ASCENDENTE=114
    DESCENDENTE=115
    PRIMER=116
    PRIMEROS=117
    LIMITE=118
    GE=119
    LE=120
    NE=121
    EQ=122
    GT=123
    LT=124
    LPAREN=125
    RPAREN=126
    PUNTO=127
    COMA=128
    FECHA=129
    NUMERO=130
    CADENA=131
    ID=132
    WS=133
    PUNTUACION=134

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ConsultaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def consultaSelect(self):
            return self.getTypedRuleContext(SpanishSQLParser.ConsultaSelectContext,0)


        def consultaInsert(self):
            return self.getTypedRuleContext(SpanishSQLParser.ConsultaInsertContext,0)


        def consultaUpdate(self):
            return self.getTypedRuleContext(SpanishSQLParser.ConsultaUpdateContext,0)


        def consultaDelete(self):
            return self.getTypedRuleContext(SpanishSQLParser.ConsultaDeleteContext,0)


        def getRuleIndex(self):
            return SpanishSQLParser.RULE_consulta

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConsulta" ):
                listener.enterConsulta(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConsulta" ):
                listener.exitConsulta(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConsulta" ):
                return visitor.visitConsulta(self)
            else:
                return visitor.visitChildren(self)




    def consulta(self):

        localctx = SpanishSQLParser.ConsultaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_consulta)
        try:
            self.state = 58
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]:
                self.enterOuterAlt(localctx, 1)
                self.state = 54
                self.consultaSelect()
                pass
            elif token in [13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]:
                self.enterOuterAlt(localctx, 2)
                self.state = 55
                self.consultaInsert()
                pass
            elif token in [25, 26, 27, 28, 39, 40, 41, 42]:
                self.enterOuterAlt(localctx, 3)
                self.state = 56
                self.consultaUpdate()
                pass
            elif token in [29, 30, 31, 32, 33, 34, 35, 36, 37, 38]:
                self.enterOuterAlt(localctx, 4)
                self.state = 57
                self.consultaDelete()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConsultaSelectContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def verboConsulta(self):
            return self.getTypedRuleContext(SpanishSQLParser.VerboConsultaContext,0)


        def seleccion(self):
            return self.getTypedRuleContext(SpanishSQLParser.SeleccionContext,0)


        def EOF(self):
            return self.getToken(SpanishSQLParser.EOF, 0)

        def HAY(self):
            return self.getToken(SpanishSQLParser.HAY, 0)

        def clausulaDonde(self):
            return self.getTypedRuleContext(SpanishSQLParser.ClausulaDondeContext,0)


        def clausulaJoin(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SpanishSQLParser.ClausulaJoinContext)
            else:
                return self.getTypedRuleContext(SpanishSQLParser.ClausulaJoinContext,i)


        def clausulaAgrupacion(self):
            return self.getTypedRuleContext(SpanishSQLParser.ClausulaAgrupacionContext,0)


        def clausulaOrden(self):
            return self.getTypedRuleContext(SpanishSQLParser.ClausulaOrdenContext,0)


        def clausulaLimite(self):
            return self.getTypedRuleContext(SpanishSQLParser.ClausulaLimiteContext,0)


        def TODOS(self):
            return self.getToken(SpanishSQLParser.TODOS, 0)

        def TODAS(self):
            return self.getToken(SpanishSQLParser.TODAS, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_consultaSelect

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConsultaSelect" ):
                listener.enterConsultaSelect(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConsultaSelect" ):
                listener.exitConsultaSelect(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConsultaSelect" ):
                return visitor.visitConsultaSelect(self)
            else:
                return visitor.visitChildren(self)




    def consultaSelect(self):

        localctx = SpanishSQLParser.ConsultaSelectContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_consultaSelect)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 60
            self.verboConsulta()
            self.state = 62
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==54 or _la==55:
                self.state = 61
                _la = self._input.LA(1)
                if not(_la==54 or _la==55):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()


            self.state = 64
            self.seleccion()
            self.state = 66
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==77:
                self.state = 65
                self.match(SpanishSQLParser.HAY)


            self.state = 69
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,3,self._ctx)
            if la_ == 1:
                self.state = 68
                self.clausulaDonde()


            self.state = 74
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==62 or _la==63 or ((((_la - 69)) & ~0x3f) == 0 and ((1 << (_la - 69)) & -9223371908005756895) != 0):
                self.state = 71
                self.clausulaJoin()
                self.state = 76
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 78
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==71:
                self.state = 77
                self.clausulaAgrupacion()


            self.state = 81
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if ((((_la - 111)) & ~0x3f) == 0 and ((1 << (_la - 111)) & 7) != 0):
                self.state = 80
                self.clausulaOrden()


            self.state = 84
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if ((((_la - 116)) & ~0x3f) == 0 and ((1 << (_la - 116)) & 7) != 0):
                self.state = 83
                self.clausulaLimite()


            self.state = 86
            self.match(SpanishSQLParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConsultaInsertContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def entidad(self):
            return self.getTypedRuleContext(SpanishSQLParser.EntidadContext,0)


        def asignacion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SpanishSQLParser.AsignacionContext)
            else:
                return self.getTypedRuleContext(SpanishSQLParser.AsignacionContext,i)


        def EOF(self):
            return self.getToken(SpanishSQLParser.EOF, 0)

        def INSERTAR(self):
            return self.getToken(SpanishSQLParser.INSERTAR, 0)

        def INSERTA(self):
            return self.getToken(SpanishSQLParser.INSERTA, 0)

        def AGREGAR(self):
            return self.getToken(SpanishSQLParser.AGREGAR, 0)

        def AGREGA(self):
            return self.getToken(SpanishSQLParser.AGREGA, 0)

        def CREAR(self):
            return self.getToken(SpanishSQLParser.CREAR, 0)

        def CREA(self):
            return self.getToken(SpanishSQLParser.CREA, 0)

        def AÑADIR(self):
            return self.getToken(SpanishSQLParser.AÑADIR, 0)

        def AÑADE(self):
            return self.getToken(SpanishSQLParser.AÑADE, 0)

        def REGISTRAR(self):
            return self.getToken(SpanishSQLParser.REGISTRAR, 0)

        def REGISTRA(self):
            return self.getToken(SpanishSQLParser.REGISTRA, 0)

        def GUARDAR(self):
            return self.getToken(SpanishSQLParser.GUARDAR, 0)

        def GUARDA(self):
            return self.getToken(SpanishSQLParser.GUARDA, 0)

        def determinante(self):
            return self.getTypedRuleContext(SpanishSQLParser.DeterminanteContext,0)


        def COMA(self, i:int=None):
            if i is None:
                return self.getTokens(SpanishSQLParser.COMA)
            else:
                return self.getToken(SpanishSQLParser.COMA, i)

        def EN(self):
            return self.getToken(SpanishSQLParser.EN, 0)

        def A(self):
            return self.getToken(SpanishSQLParser.A, 0)

        def AL(self):
            return self.getToken(SpanishSQLParser.AL, 0)

        def CON(self):
            return self.getToken(SpanishSQLParser.CON, 0)

        def VALORES(self):
            return self.getToken(SpanishSQLParser.VALORES, 0)

        def valorNombre(self):
            return self.getTypedRuleContext(SpanishSQLParser.ValorNombreContext,0)


        def LLAMADO(self):
            return self.getToken(SpanishSQLParser.LLAMADO, 0)

        def LLAMADA(self):
            return self.getToken(SpanishSQLParser.LLAMADA, 0)

        def datoNatural(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SpanishSQLParser.DatoNaturalContext)
            else:
                return self.getTypedRuleContext(SpanishSQLParser.DatoNaturalContext,i)


        def Y(self, i:int=None):
            if i is None:
                return self.getTokens(SpanishSQLParser.Y)
            else:
                return self.getToken(SpanishSQLParser.Y, i)

        def NOMBRE(self):
            return self.getToken(SpanishSQLParser.NOMBRE, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_consultaInsert

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConsultaInsert" ):
                listener.enterConsultaInsert(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConsultaInsert" ):
                listener.exitConsultaInsert(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConsultaInsert" ):
                return visitor.visitConsultaInsert(self)
            else:
                return visitor.visitChildren(self)




    def consultaInsert(self):

        localctx = SpanishSQLParser.ConsultaInsertContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_consultaInsert)
        self._la = 0 # Token type
        try:
            self.state = 154
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,20,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 88
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 33546240) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 90
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 64)) & ~0x3f) == 0 and ((1 << (_la - 64)) & 7) != 0):
                    self.state = 89
                    _la = self._input.LA(1)
                    if not(((((_la - 64)) & ~0x3f) == 0 and ((1 << (_la - 64)) & 7) != 0)):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                self.state = 93
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4539628424389459968) != 0):
                    self.state = 92
                    self.determinante()


                self.state = 95
                self.entidad()
                self.state = 97
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==53 or _la==69:
                    self.state = 96
                    _la = self._input.LA(1)
                    if not(_la==53 or _la==69):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                self.state = 99
                self.asignacion()
                self.state = 104
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==128:
                    self.state = 100
                    self.match(SpanishSQLParser.COMA)
                    self.state = 101
                    self.asignacion()
                    self.state = 106
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 107
                self.match(SpanishSQLParser.EOF)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 109
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 33546240) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 111
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 64)) & ~0x3f) == 0 and ((1 << (_la - 64)) & 7) != 0):
                    self.state = 110
                    _la = self._input.LA(1)
                    if not(((((_la - 64)) & ~0x3f) == 0 and ((1 << (_la - 64)) & 7) != 0)):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                self.state = 114
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4539628424389459968) != 0):
                    self.state = 113
                    self.determinante()


                self.state = 116
                self.entidad()
                self.state = 117
                _la = self._input.LA(1)
                if not(_la==43 or _la==44):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 118
                self.valorNombre()
                self.state = 128
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==69:
                    self.state = 119
                    self.match(SpanishSQLParser.CON)
                    self.state = 120
                    self.datoNatural()
                    self.state = 125
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    while _la==74 or _la==128:
                        self.state = 121
                        _la = self._input.LA(1)
                        if not(_la==74 or _la==128):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 122
                        self.datoNatural()
                        self.state = 127
                        self._errHandler.sync(self)
                        _la = self._input.LA(1)



                self.state = 130
                self.match(SpanishSQLParser.EOF)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 132
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 33546240) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 134
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if ((((_la - 64)) & ~0x3f) == 0 and ((1 << (_la - 64)) & 7) != 0):
                    self.state = 133
                    _la = self._input.LA(1)
                    if not(((((_la - 64)) & ~0x3f) == 0 and ((1 << (_la - 64)) & 7) != 0)):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                self.state = 137
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4539628424389459968) != 0):
                    self.state = 136
                    self.determinante()


                self.state = 139
                self.entidad()
                self.state = 141
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==69:
                    self.state = 140
                    self.match(SpanishSQLParser.CON)


                self.state = 143
                self.match(SpanishSQLParser.NOMBRE)
                self.state = 144
                self.valorNombre()
                self.state = 149
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==74 or _la==128:
                    self.state = 145
                    _la = self._input.LA(1)
                    if not(_la==74 or _la==128):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 146
                    self.datoNatural()
                    self.state = 151
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 152
                self.match(SpanishSQLParser.EOF)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConsultaUpdateContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def entidad(self):
            return self.getTypedRuleContext(SpanishSQLParser.EntidadContext,0)


        def asignacion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SpanishSQLParser.AsignacionContext)
            else:
                return self.getTypedRuleContext(SpanishSQLParser.AsignacionContext,i)


        def clausulaDonde(self):
            return self.getTypedRuleContext(SpanishSQLParser.ClausulaDondeContext,0)


        def EOF(self):
            return self.getToken(SpanishSQLParser.EOF, 0)

        def ACTUALIZAR(self):
            return self.getToken(SpanishSQLParser.ACTUALIZAR, 0)

        def ACTUALIZA(self):
            return self.getToken(SpanishSQLParser.ACTUALIZA, 0)

        def MODIFICAR(self):
            return self.getToken(SpanishSQLParser.MODIFICAR, 0)

        def MODIFICA(self):
            return self.getToken(SpanishSQLParser.MODIFICA, 0)

        def CAMBIAR(self):
            return self.getToken(SpanishSQLParser.CAMBIAR, 0)

        def CAMBIA(self):
            return self.getToken(SpanishSQLParser.CAMBIA, 0)

        def PONER(self):
            return self.getToken(SpanishSQLParser.PONER, 0)

        def PONE(self):
            return self.getToken(SpanishSQLParser.PONE, 0)

        def ESTABLECE(self):
            return self.getToken(SpanishSQLParser.ESTABLECE, 0)

        def ESTABLECER(self):
            return self.getToken(SpanishSQLParser.ESTABLECER, 0)

        def ASIGNAR(self):
            return self.getToken(SpanishSQLParser.ASIGNAR, 0)

        def CON(self):
            return self.getToken(SpanishSQLParser.CON, 0)

        def COMA(self, i:int=None):
            if i is None:
                return self.getTokens(SpanishSQLParser.COMA)
            else:
                return self.getToken(SpanishSQLParser.COMA, i)

        def asignacionNatural(self):
            return self.getTypedRuleContext(SpanishSQLParser.AsignacionNaturalContext,0)


        def EN(self):
            return self.getToken(SpanishSQLParser.EN, 0)

        def valorNombre(self):
            return self.getTypedRuleContext(SpanishSQLParser.ValorNombreContext,0)


        def determinante(self):
            return self.getTypedRuleContext(SpanishSQLParser.DeterminanteContext,0)


        def LOS(self):
            return self.getToken(SpanishSQLParser.LOS, 0)

        def LAS(self):
            return self.getToken(SpanishSQLParser.LAS, 0)

        def LLAMADO(self):
            return self.getToken(SpanishSQLParser.LLAMADO, 0)

        def LLAMADA(self):
            return self.getToken(SpanishSQLParser.LLAMADA, 0)

        def ESTABLECIENDO(self):
            return self.getToken(SpanishSQLParser.ESTABLECIENDO, 0)

        def PONIENDO(self):
            return self.getToken(SpanishSQLParser.PONIENDO, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_consultaUpdate

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConsultaUpdate" ):
                listener.enterConsultaUpdate(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConsultaUpdate" ):
                listener.exitConsultaUpdate(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConsultaUpdate" ):
                return visitor.visitConsultaUpdate(self)
            else:
                return visitor.visitChildren(self)




    def consultaUpdate(self):

        localctx = SpanishSQLParser.ConsultaUpdateContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_consultaUpdate)
        self._la = 0 # Token type
        try:
            self.state = 201
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,26,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 156
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 8246840524800) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 157
                self.entidad()
                self.state = 158
                _la = self._input.LA(1)
                if not(((((_la - 48)) & ~0x3f) == 0 and ((1 << (_la - 48)) & 2097171) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 159
                self.asignacion()
                self.state = 164
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==128:
                    self.state = 160
                    self.match(SpanishSQLParser.COMA)
                    self.state = 161
                    self.asignacion()
                    self.state = 166
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 167
                self.clausulaDonde()
                self.state = 168
                self.match(SpanishSQLParser.EOF)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 170
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 8246337208320) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 172
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==58 or _la==59:
                    self.state = 171
                    _la = self._input.LA(1)
                    if not(_la==58 or _la==59):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                self.state = 174
                self.asignacionNatural()
                self.state = 175
                self.match(SpanishSQLParser.EN)
                self.state = 177
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4539628424389459968) != 0):
                    self.state = 176
                    self.determinante()


                self.state = 179
                self.entidad()
                self.state = 180
                self.valorNombre()
                self.state = 181
                self.match(SpanishSQLParser.EOF)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 183
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 8246840524800) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 185
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4539628424389459968) != 0):
                    self.state = 184
                    self.determinante()


                self.state = 187
                self.entidad()
                self.state = 188
                _la = self._input.LA(1)
                if not(_la==43 or _la==44):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 189
                self.valorNombre()
                self.state = 190
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 8725724278030336) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 191
                self.asignacion()
                self.state = 196
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==128:
                    self.state = 192
                    self.match(SpanishSQLParser.COMA)
                    self.state = 193
                    self.asignacion()
                    self.state = 198
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 199
                self.match(SpanishSQLParser.EOF)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConsultaDeleteContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def entidad(self):
            return self.getTypedRuleContext(SpanishSQLParser.EntidadContext,0)


        def clausulaDonde(self):
            return self.getTypedRuleContext(SpanishSQLParser.ClausulaDondeContext,0)


        def EOF(self):
            return self.getToken(SpanishSQLParser.EOF, 0)

        def ELIMINAR(self):
            return self.getToken(SpanishSQLParser.ELIMINAR, 0)

        def ELIMINA(self):
            return self.getToken(SpanishSQLParser.ELIMINA, 0)

        def BORRAR(self):
            return self.getToken(SpanishSQLParser.BORRAR, 0)

        def BORRA(self):
            return self.getToken(SpanishSQLParser.BORRA, 0)

        def QUITAR(self):
            return self.getToken(SpanishSQLParser.QUITAR, 0)

        def QUITA(self):
            return self.getToken(SpanishSQLParser.QUITA, 0)

        def RETIRAR(self):
            return self.getToken(SpanishSQLParser.RETIRAR, 0)

        def RETIRA(self):
            return self.getToken(SpanishSQLParser.RETIRA, 0)

        def SUPRIMIR(self):
            return self.getToken(SpanishSQLParser.SUPRIMIR, 0)

        def SUPRIME(self):
            return self.getToken(SpanishSQLParser.SUPRIME, 0)

        def atributoSimple(self):
            return self.getTypedRuleContext(SpanishSQLParser.AtributoSimpleContext,0)


        def valorNombre(self):
            return self.getTypedRuleContext(SpanishSQLParser.ValorNombreContext,0)


        def CON(self):
            return self.getToken(SpanishSQLParser.CON, 0)

        def NOMBRE(self):
            return self.getToken(SpanishSQLParser.NOMBRE, 0)

        def determinante(self):
            return self.getTypedRuleContext(SpanishSQLParser.DeterminanteContext,0)


        def CUYO(self):
            return self.getToken(SpanishSQLParser.CUYO, 0)

        def CUYA(self):
            return self.getToken(SpanishSQLParser.CUYA, 0)

        def SEA(self):
            return self.getToken(SpanishSQLParser.SEA, 0)

        def ES(self):
            return self.getToken(SpanishSQLParser.ES, 0)

        def LLAMADO(self):
            return self.getToken(SpanishSQLParser.LLAMADO, 0)

        def LLAMADA(self):
            return self.getToken(SpanishSQLParser.LLAMADA, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_consultaDelete

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterConsultaDelete" ):
                listener.enterConsultaDelete(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitConsultaDelete" ):
                listener.exitConsultaDelete(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConsultaDelete" ):
                return visitor.visitConsultaDelete(self)
            else:
                return visitor.visitChildren(self)




    def consultaDelete(self):

        localctx = SpanishSQLParser.ConsultaDeleteContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_consultaDelete)
        self._la = 0 # Token type
        try:
            self.state = 229
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,29,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 203
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 549218942976) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 204
                self.entidad()
                self.state = 205
                self.clausulaDonde()
                self.state = 206
                self.match(SpanishSQLParser.EOF)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 208
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 549218942976) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 210
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4539628424389459968) != 0):
                    self.state = 209
                    self.determinante()


                self.state = 212
                self.entidad()
                self.state = 225
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [95, 96]:
                    self.state = 213
                    _la = self._input.LA(1)
                    if not(_la==95 or _la==96):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 214
                    self.atributoSimple()
                    self.state = 215
                    _la = self._input.LA(1)
                    if not(_la==46 or _la==47):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 216
                    self.valorNombre()
                    pass
                elif token in [43, 44]:
                    self.state = 218
                    _la = self._input.LA(1)
                    if not(_la==43 or _la==44):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 219
                    self.valorNombre()
                    pass
                elif token in [69]:
                    self.state = 220
                    self.match(SpanishSQLParser.CON)
                    self.state = 221
                    self.match(SpanishSQLParser.NOMBRE)
                    self.state = 222
                    self.valorNombre()
                    pass
                elif token in [45]:
                    self.state = 223
                    self.match(SpanishSQLParser.NOMBRE)
                    self.state = 224
                    self.valorNombre()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 227
                self.match(SpanishSQLParser.EOF)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AsignacionNaturalContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def atributoSimple(self):
            return self.getTypedRuleContext(SpanishSQLParser.AtributoSimpleContext,0)


        def A(self):
            return self.getToken(SpanishSQLParser.A, 0)

        def valor(self):
            return self.getTypedRuleContext(SpanishSQLParser.ValorContext,0)


        def getRuleIndex(self):
            return SpanishSQLParser.RULE_asignacionNatural

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAsignacionNatural" ):
                listener.enterAsignacionNatural(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAsignacionNatural" ):
                listener.exitAsignacionNatural(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAsignacionNatural" ):
                return visitor.visitAsignacionNatural(self)
            else:
                return visitor.visitChildren(self)




    def asignacionNatural(self):

        localctx = SpanishSQLParser.AsignacionNaturalContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_asignacionNatural)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 231
            self.atributoSimple()
            self.state = 232
            self.match(SpanishSQLParser.A)
            self.state = 233
            self.valor()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DatoNaturalContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def valor(self):
            return self.getTypedRuleContext(SpanishSQLParser.ValorContext,0)


        def atributoSimple(self):
            return self.getTypedRuleContext(SpanishSQLParser.AtributoSimpleContext,0)


        def EQ(self):
            return self.getToken(SpanishSQLParser.EQ, 0)

        def IGUAL(self):
            return self.getToken(SpanishSQLParser.IGUAL, 0)

        def A(self):
            return self.getToken(SpanishSQLParser.A, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_datoNatural

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDatoNatural" ):
                listener.enterDatoNatural(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDatoNatural" ):
                listener.exitDatoNatural(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDatoNatural" ):
                return visitor.visitDatoNatural(self)
            else:
                return visitor.visitChildren(self)




    def datoNatural(self):

        localctx = SpanishSQLParser.DatoNaturalContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_datoNatural)
        self._la = 0 # Token type
        try:
            self.state = 248
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,32,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 235
                self.valor()
                self.state = 236
                self.atributoSimple()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 238
                self.atributoSimple()
                self.state = 244
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [122]:
                    self.state = 239
                    self.match(SpanishSQLParser.EQ)
                    pass
                elif token in [81]:
                    self.state = 240
                    self.match(SpanishSQLParser.IGUAL)
                    self.state = 242
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if _la==65:
                        self.state = 241
                        self.match(SpanishSQLParser.A)


                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 246
                self.valor()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AsignacionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def atributoSimple(self):
            return self.getTypedRuleContext(SpanishSQLParser.AtributoSimpleContext,0)


        def valor(self):
            return self.getTypedRuleContext(SpanishSQLParser.ValorContext,0)


        def EQ(self):
            return self.getToken(SpanishSQLParser.EQ, 0)

        def IGUAL(self):
            return self.getToken(SpanishSQLParser.IGUAL, 0)

        def A(self):
            return self.getToken(SpanishSQLParser.A, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_asignacion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAsignacion" ):
                listener.enterAsignacion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAsignacion" ):
                listener.exitAsignacion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAsignacion" ):
                return visitor.visitAsignacion(self)
            else:
                return visitor.visitChildren(self)




    def asignacion(self):

        localctx = SpanishSQLParser.AsignacionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_asignacion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 250
            self.atributoSimple()
            self.state = 256
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [122]:
                self.state = 251
                self.match(SpanishSQLParser.EQ)
                pass
            elif token in [81]:
                self.state = 252
                self.match(SpanishSQLParser.IGUAL)
                self.state = 254
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==65:
                    self.state = 253
                    self.match(SpanishSQLParser.A)


                pass
            else:
                raise NoViableAltException(self)

            self.state = 258
            self.valor()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class VerboConsultaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MUESTRAME(self):
            return self.getToken(SpanishSQLParser.MUESTRAME, 0)

        def MOSTRAR(self):
            return self.getToken(SpanishSQLParser.MOSTRAR, 0)

        def LISTA(self):
            return self.getToken(SpanishSQLParser.LISTA, 0)

        def LISTAR(self):
            return self.getToken(SpanishSQLParser.LISTAR, 0)

        def DAME(self):
            return self.getToken(SpanishSQLParser.DAME, 0)

        def CONSULTA(self):
            return self.getToken(SpanishSQLParser.CONSULTA, 0)

        def EXPONGA(self):
            return self.getToken(SpanishSQLParser.EXPONGA, 0)

        def SELECCIONA(self):
            return self.getToken(SpanishSQLParser.SELECCIONA, 0)

        def CALCULA(self):
            return self.getToken(SpanishSQLParser.CALCULA, 0)

        def CUENTA(self):
            return self.getToken(SpanishSQLParser.CUENTA, 0)

        def CUANTOS(self):
            return self.getToken(SpanishSQLParser.CUANTOS, 0)

        def CUANTAS(self):
            return self.getToken(SpanishSQLParser.CUANTAS, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_verboConsulta

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVerboConsulta" ):
                listener.enterVerboConsulta(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVerboConsulta" ):
                listener.exitVerboConsulta(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVerboConsulta" ):
                return visitor.visitVerboConsulta(self)
            else:
                return visitor.visitChildren(self)




    def verboConsulta(self):

        localctx = SpanishSQLParser.VerboConsultaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_verboConsulta)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 260
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 8190) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class DeterminanteContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EL(self):
            return self.getToken(SpanishSQLParser.EL, 0)

        def LA(self):
            return self.getToken(SpanishSQLParser.LA, 0)

        def LOS(self):
            return self.getToken(SpanishSQLParser.LOS, 0)

        def LAS(self):
            return self.getToken(SpanishSQLParser.LAS, 0)

        def UN(self):
            return self.getToken(SpanishSQLParser.UN, 0)

        def UNA(self):
            return self.getToken(SpanishSQLParser.UNA, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_determinante

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDeterminante" ):
                listener.enterDeterminante(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDeterminante" ):
                listener.exitDeterminante(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDeterminante" ):
                return visitor.visitDeterminante(self)
            else:
                return visitor.visitChildren(self)




    def determinante(self):

        localctx = SpanishSQLParser.DeterminanteContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_determinante)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 262
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 4539628424389459968) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IdentificadorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(SpanishSQLParser.ID, 0)

        def ORDEN(self):
            return self.getToken(SpanishSQLParser.ORDEN, 0)

        def PROMEDIO(self):
            return self.getToken(SpanishSQLParser.PROMEDIO, 0)

        def SUMA(self):
            return self.getToken(SpanishSQLParser.SUMA, 0)

        def MINIMO(self):
            return self.getToken(SpanishSQLParser.MINIMO, 0)

        def MAXIMO(self):
            return self.getToken(SpanishSQLParser.MAXIMO, 0)

        def CANTIDAD(self):
            return self.getToken(SpanishSQLParser.CANTIDAD, 0)

        def LIMITE(self):
            return self.getToken(SpanishSQLParser.LIMITE, 0)

        def NOMBRE(self):
            return self.getToken(SpanishSQLParser.NOMBRE, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_identificador

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIdentificador" ):
                listener.enterIdentificador(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIdentificador" ):
                listener.exitIdentificador(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIdentificador" ):
                return visitor.visitIdentificador(self)
            else:
                return visitor.visitChildren(self)




    def identificador(self):

        localctx = SpanishSQLParser.IdentificadorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_identificador)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 264
            _la = self._input.LA(1)
            if not(_la==45 or ((((_la - 106)) & ~0x3f) == 0 and ((1 << (_la - 106)) & 67113023) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class EntidadContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def identificador(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SpanishSQLParser.IdentificadorContext)
            else:
                return self.getTypedRuleContext(SpanishSQLParser.IdentificadorContext,i)


        def DE(self):
            return self.getToken(SpanishSQLParser.DE, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_entidad

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEntidad" ):
                listener.enterEntidad(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEntidad" ):
                listener.exitEntidad(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEntidad" ):
                return visitor.visitEntidad(self)
            else:
                return visitor.visitChildren(self)




    def entidad(self):

        localctx = SpanishSQLParser.EntidadContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_entidad)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 266
            self.identificador()
            self.state = 269
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,35,self._ctx)
            if la_ == 1:
                self.state = 267
                self.match(SpanishSQLParser.DE)
                self.state = 268
                self.identificador()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AtributoSimpleContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def identificador(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SpanishSQLParser.IdentificadorContext)
            else:
                return self.getTypedRuleContext(SpanishSQLParser.IdentificadorContext,i)


        def DE(self):
            return self.getToken(SpanishSQLParser.DE, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_atributoSimple

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAtributoSimple" ):
                listener.enterAtributoSimple(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAtributoSimple" ):
                listener.exitAtributoSimple(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAtributoSimple" ):
                return visitor.visitAtributoSimple(self)
            else:
                return visitor.visitChildren(self)




    def atributoSimple(self):

        localctx = SpanishSQLParser.AtributoSimpleContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_atributoSimple)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 271
            self.identificador()
            self.state = 274
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,36,self._ctx)
            if la_ == 1:
                self.state = 272
                self.match(SpanishSQLParser.DE)
                self.state = 273
                self.identificador()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AtributoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def atributoSimple(self):
            return self.getTypedRuleContext(SpanishSQLParser.AtributoSimpleContext,0)


        def agregado(self):
            return self.getTypedRuleContext(SpanishSQLParser.AgregadoContext,0)


        def getRuleIndex(self):
            return SpanishSQLParser.RULE_atributo

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAtributo" ):
                listener.enterAtributo(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAtributo" ):
                listener.exitAtributo(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAtributo" ):
                return visitor.visitAtributo(self)
            else:
                return visitor.visitChildren(self)




    def atributo(self):

        localctx = SpanishSQLParser.AtributoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_atributo)
        try:
            self.state = 278
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,37,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 276
                self.atributoSimple()
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 277
                self.agregado()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class SeleccionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def entidad(self):
            return self.getTypedRuleContext(SpanishSQLParser.EntidadContext,0)


        def determinante(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SpanishSQLParser.DeterminanteContext)
            else:
                return self.getTypedRuleContext(SpanishSQLParser.DeterminanteContext,i)


        def limiteInicial(self):
            return self.getTypedRuleContext(SpanishSQLParser.LimiteInicialContext,0)


        def proyeccion(self):
            return self.getTypedRuleContext(SpanishSQLParser.ProyeccionContext,0)


        def DE(self):
            return self.getToken(SpanishSQLParser.DE, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_seleccion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSeleccion" ):
                listener.enterSeleccion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSeleccion" ):
                listener.exitSeleccion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSeleccion" ):
                return visitor.visitSeleccion(self)
            else:
                return visitor.visitChildren(self)




    def seleccion(self):

        localctx = SpanishSQLParser.SeleccionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_seleccion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 281
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,38,self._ctx)
            if la_ == 1:
                self.state = 280
                self.determinante()


            self.state = 284
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,39,self._ctx)
            if la_ == 1:
                self.state = 283
                self.limiteInicial()


            self.state = 289
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,40,self._ctx)
            if la_ == 1:
                self.state = 286
                self.proyeccion()
                self.state = 287
                self.match(SpanishSQLParser.DE)


            self.state = 292
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4539628424389459968) != 0):
                self.state = 291
                self.determinante()


            self.state = 294
            self.entidad()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class LimiteInicialContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMERO(self):
            return self.getToken(SpanishSQLParser.NUMERO, 0)

        def PRIMER(self):
            return self.getToken(SpanishSQLParser.PRIMER, 0)

        def PRIMEROS(self):
            return self.getToken(SpanishSQLParser.PRIMEROS, 0)

        def LIMITE(self):
            return self.getToken(SpanishSQLParser.LIMITE, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_limiteInicial

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLimiteInicial" ):
                listener.enterLimiteInicial(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLimiteInicial" ):
                listener.exitLimiteInicial(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLimiteInicial" ):
                return visitor.visitLimiteInicial(self)
            else:
                return visitor.visitChildren(self)




    def limiteInicial(self):

        localctx = SpanishSQLParser.LimiteInicialContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_limiteInicial)
        self._la = 0 # Token type
        try:
            self.state = 299
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [116, 117, 118]:
                self.enterOuterAlt(localctx, 1)
                self.state = 296
                _la = self._input.LA(1)
                if not(((((_la - 116)) & ~0x3f) == 0 and ((1 << (_la - 116)) & 7) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 297
                self.match(SpanishSQLParser.NUMERO)
                pass
            elif token in [130]:
                self.enterOuterAlt(localctx, 2)
                self.state = 298
                self.match(SpanishSQLParser.NUMERO)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ProyeccionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def atributo(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SpanishSQLParser.AtributoContext)
            else:
                return self.getTypedRuleContext(SpanishSQLParser.AtributoContext,i)


        def Y(self, i:int=None):
            if i is None:
                return self.getTokens(SpanishSQLParser.Y)
            else:
                return self.getToken(SpanishSQLParser.Y, i)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_proyeccion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProyeccion" ):
                listener.enterProyeccion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProyeccion" ):
                listener.exitProyeccion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProyeccion" ):
                return visitor.visitProyeccion(self)
            else:
                return visitor.visitChildren(self)




    def proyeccion(self):

        localctx = SpanishSQLParser.ProyeccionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_proyeccion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 301
            self.atributo()
            self.state = 306
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==74:
                self.state = 302
                self.match(SpanishSQLParser.Y)
                self.state = 303
                self.atributo()
                self.state = 308
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AgregadoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def DE(self):
            return self.getToken(SpanishSQLParser.DE, 0)

        def atributoSimple(self):
            return self.getTypedRuleContext(SpanishSQLParser.AtributoSimpleContext,0)


        def PROMEDIO(self):
            return self.getToken(SpanishSQLParser.PROMEDIO, 0)

        def SUMA(self):
            return self.getToken(SpanishSQLParser.SUMA, 0)

        def MINIMO(self):
            return self.getToken(SpanishSQLParser.MINIMO, 0)

        def MAXIMO(self):
            return self.getToken(SpanishSQLParser.MAXIMO, 0)

        def CANTIDAD(self):
            return self.getToken(SpanishSQLParser.CANTIDAD, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_agregado

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAgregado" ):
                listener.enterAgregado(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAgregado" ):
                listener.exitAgregado(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAgregado" ):
                return visitor.visitAgregado(self)
            else:
                return visitor.visitChildren(self)




    def agregado(self):

        localctx = SpanishSQLParser.AgregadoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_agregado)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 309
            _la = self._input.LA(1)
            if not(((((_la - 106)) & ~0x3f) == 0 and ((1 << (_la - 106)) & 31) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 310
            self.match(SpanishSQLParser.DE)
            self.state = 311
            self.atributoSimple()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ClausulaDondeContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def condicion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SpanishSQLParser.CondicionContext)
            else:
                return self.getTypedRuleContext(SpanishSQLParser.CondicionContext,i)


        def DONDE(self):
            return self.getToken(SpanishSQLParser.DONDE, 0)

        def QUE(self):
            return self.getToken(SpanishSQLParser.QUE, 0)

        def CON(self):
            return self.getToken(SpanishSQLParser.CON, 0)

        def CUYO(self):
            return self.getToken(SpanishSQLParser.CUYO, 0)

        def CUYA(self):
            return self.getToken(SpanishSQLParser.CUYA, 0)

        def Y(self, i:int=None):
            if i is None:
                return self.getTokens(SpanishSQLParser.Y)
            else:
                return self.getToken(SpanishSQLParser.Y, i)

        def O(self, i:int=None):
            if i is None:
                return self.getTokens(SpanishSQLParser.O)
            else:
                return self.getToken(SpanishSQLParser.O, i)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_clausulaDonde

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterClausulaDonde" ):
                listener.enterClausulaDonde(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitClausulaDonde" ):
                listener.exitClausulaDonde(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitClausulaDonde" ):
                return visitor.visitClausulaDonde(self)
            else:
                return visitor.visitChildren(self)




    def clausulaDonde(self):

        localctx = SpanishSQLParser.ClausulaDondeContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_clausulaDonde)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 313
            _la = self._input.LA(1)
            if not(((((_la - 67)) & ~0x3f) == 0 and ((1 << (_la - 67)) & 805306375) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 314
            self.condicion()
            self.state = 319
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,44,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 315
                    _la = self._input.LA(1)
                    if not(_la==74 or _la==75):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()
                    self.state = 316
                    self.condicion() 
                self.state = 321
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,44,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ClausulaJoinContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def entidad(self):
            return self.getTypedRuleContext(SpanishSQLParser.EntidadContext,0)


        def Y(self):
            return self.getToken(SpanishSQLParser.Y, 0)

        def CON(self):
            return self.getToken(SpanishSQLParser.CON, 0)

        def SUS(self):
            return self.getToken(SpanishSQLParser.SUS, 0)

        def determinante(self):
            return self.getTypedRuleContext(SpanishSQLParser.DeterminanteContext,0)


        def DE(self):
            return self.getToken(SpanishSQLParser.DE, 0)

        def DEL(self):
            return self.getToken(SpanishSQLParser.DEL, 0)

        def valorNombre(self):
            return self.getTypedRuleContext(SpanishSQLParser.ValorNombreContext,0)


        def PERTENECE(self):
            return self.getToken(SpanishSQLParser.PERTENECE, 0)

        def PERTENECEN(self):
            return self.getToken(SpanishSQLParser.PERTENECEN, 0)

        def ASOCIADO(self):
            return self.getToken(SpanishSQLParser.ASOCIADO, 0)

        def ASOCIADOS(self):
            return self.getToken(SpanishSQLParser.ASOCIADOS, 0)

        def A(self):
            return self.getToken(SpanishSQLParser.A, 0)

        def ID(self):
            return self.getToken(SpanishSQLParser.ID, 0)

        def POR(self):
            return self.getToken(SpanishSQLParser.POR, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_clausulaJoin

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterClausulaJoin" ):
                listener.enterClausulaJoin(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitClausulaJoin" ):
                listener.exitClausulaJoin(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitClausulaJoin" ):
                return visitor.visitClausulaJoin(self)
            else:
                return visitor.visitChildren(self)




    def clausulaJoin(self):

        localctx = SpanishSQLParser.ClausulaJoinContext(self, self._ctx, self.state)
        self.enterRule(localctx, 38, self.RULE_clausulaJoin)
        self._la = 0 # Token type
        try:
            self.state = 358
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [69, 74]:
                self.enterOuterAlt(localctx, 1)
                self.state = 322
                _la = self._input.LA(1)
                if not(_la==69 or _la==74):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 324
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==78:
                    self.state = 323
                    self.match(SpanishSQLParser.SUS)


                self.state = 327
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4539628424389459968) != 0):
                    self.state = 326
                    self.determinante()


                self.state = 329
                self.entidad()
                pass
            elif token in [62, 63]:
                self.enterOuterAlt(localctx, 2)
                self.state = 330
                _la = self._input.LA(1)
                if not(_la==62 or _la==63):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 332
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4539628424389459968) != 0):
                    self.state = 331
                    self.determinante()


                self.state = 334
                self.entidad()
                self.state = 336
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,48,self._ctx)
                if la_ == 1:
                    self.state = 335
                    self.valorNombre()


                pass
            elif token in [102, 103, 104, 105]:
                self.enterOuterAlt(localctx, 3)
                self.state = 338
                _la = self._input.LA(1)
                if not(((((_la - 102)) & ~0x3f) == 0 and ((1 << (_la - 102)) & 15) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 340
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==65 or _la==69:
                    self.state = 339
                    _la = self._input.LA(1)
                    if not(_la==65 or _la==69):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                self.state = 343
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4539628424389459968) != 0):
                    self.state = 342
                    self.determinante()


                self.state = 345
                self.entidad()
                self.state = 347
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,51,self._ctx)
                if la_ == 1:
                    self.state = 346
                    self.valorNombre()


                pass
            elif token in [132]:
                self.enterOuterAlt(localctx, 4)
                self.state = 349
                self.match(SpanishSQLParser.ID)
                self.state = 350
                self.match(SpanishSQLParser.POR)
                self.state = 352
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4539628424389459968) != 0):
                    self.state = 351
                    self.determinante()


                self.state = 354
                self.entidad()
                self.state = 356
                self._errHandler.sync(self)
                la_ = self._interp.adaptivePredict(self._input,53,self._ctx)
                if la_ == 1:
                    self.state = 355
                    self.valorNombre()


                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ValorNombreContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CADENA(self):
            return self.getToken(SpanishSQLParser.CADENA, 0)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(SpanishSQLParser.ID)
            else:
                return self.getToken(SpanishSQLParser.ID, i)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_valorNombre

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterValorNombre" ):
                listener.enterValorNombre(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitValorNombre" ):
                listener.exitValorNombre(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitValorNombre" ):
                return visitor.visitValorNombre(self)
            else:
                return visitor.visitChildren(self)




    def valorNombre(self):

        localctx = SpanishSQLParser.ValorNombreContext(self, self._ctx, self.state)
        self.enterRule(localctx, 40, self.RULE_valorNombre)
        try:
            self.state = 366
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [131]:
                self.enterOuterAlt(localctx, 1)
                self.state = 360
                self.match(SpanishSQLParser.CADENA)
                pass
            elif token in [132]:
                self.enterOuterAlt(localctx, 2)
                self.state = 362 
                self._errHandler.sync(self)
                _alt = 1
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt == 1:
                        self.state = 361
                        self.match(SpanishSQLParser.ID)

                    else:
                        raise NoViableAltException(self)
                    self.state = 364 
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,55,self._ctx)

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CondicionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def atributo(self):
            return self.getTypedRuleContext(SpanishSQLParser.AtributoContext,0)


        def operador(self):
            return self.getTypedRuleContext(SpanishSQLParser.OperadorContext,0)


        def valor(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(SpanishSQLParser.ValorContext)
            else:
                return self.getTypedRuleContext(SpanishSQLParser.ValorContext,i)


        def atributoSimple(self):
            return self.getTypedRuleContext(SpanishSQLParser.AtributoSimpleContext,0)


        def ENTRE(self):
            return self.getToken(SpanishSQLParser.ENTRE, 0)

        def Y(self):
            return self.getToken(SpanishSQLParser.Y, 0)

        def CONTIENE(self):
            return self.getToken(SpanishSQLParser.CONTIENE, 0)

        def CADENA(self):
            return self.getToken(SpanishSQLParser.CADENA, 0)

        def EMPIEZA(self):
            return self.getToken(SpanishSQLParser.EMPIEZA, 0)

        def CON(self):
            return self.getToken(SpanishSQLParser.CON, 0)

        def TERMINA(self):
            return self.getToken(SpanishSQLParser.TERMINA, 0)

        def COMO(self):
            return self.getToken(SpanishSQLParser.COMO, 0)

        def NUMERO(self):
            return self.getToken(SpanishSQLParser.NUMERO, 0)

        def NO(self):
            return self.getToken(SpanishSQLParser.NO, 0)

        def DE(self):
            return self.getToken(SpanishSQLParser.DE, 0)

        def DESDE(self):
            return self.getToken(SpanishSQLParser.DESDE, 0)

        def A(self):
            return self.getToken(SpanishSQLParser.A, 0)

        def HASTA(self):
            return self.getToken(SpanishSQLParser.HASTA, 0)

        def TIENE(self):
            return self.getToken(SpanishSQLParser.TIENE, 0)

        def TIENEN(self):
            return self.getToken(SpanishSQLParser.TIENEN, 0)

        def TENGAN(self):
            return self.getToken(SpanishSQLParser.TENGAN, 0)

        def HAY(self):
            return self.getToken(SpanishSQLParser.HAY, 0)

        def ID(self):
            return self.getToken(SpanishSQLParser.ID, 0)

        def QUE(self):
            return self.getToken(SpanishSQLParser.QUE, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_condicion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCondicion" ):
                listener.enterCondicion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCondicion" ):
                listener.exitCondicion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCondicion" ):
                return visitor.visitCondicion(self)
            else:
                return visitor.visitChildren(self)




    def condicion(self):

        localctx = SpanishSQLParser.CondicionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 42, self.RULE_condicion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 369
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==76:
                self.state = 368
                self.match(SpanishSQLParser.NO)


            self.state = 372
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,58,self._ctx)
            if la_ == 1:
                self.state = 371
                _la = self._input.LA(1)
                if not(((((_la - 77)) & ~0x3f) == 0 and ((1 << (_la - 77)) & 36028797026304001) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()


            self.state = 432
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,62,self._ctx)
            if la_ == 1:
                self.state = 374
                self.atributo()
                self.state = 375
                self.operador()
                self.state = 376
                self.valor()
                pass

            elif la_ == 2:
                self.state = 378
                self.operador()
                self.state = 379
                self.valor()
                self.state = 380
                self.atributoSimple()
                pass

            elif la_ == 3:
                self.state = 382
                self.atributo()
                self.state = 383
                self.match(SpanishSQLParser.ENTRE)
                self.state = 384
                self.valor()
                self.state = 385
                self.match(SpanishSQLParser.Y)
                self.state = 386
                self.valor()
                pass

            elif la_ == 4:
                self.state = 388
                self.match(SpanishSQLParser.ENTRE)
                self.state = 389
                self.valor()
                self.state = 390
                self.match(SpanishSQLParser.Y)
                self.state = 391
                self.valor()
                self.state = 392
                self.atributoSimple()
                pass

            elif la_ == 5:
                self.state = 394
                self.atributo()
                self.state = 395
                _la = self._input.LA(1)
                if not(_la==62 or _la==93):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 396
                self.valor()
                self.state = 397
                _la = self._input.LA(1)
                if not(_la==65 or _la==94):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 398
                self.valor()
                pass

            elif la_ == 6:
                self.state = 400
                self.atributoSimple()
                self.state = 402
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==67:
                    self.state = 401
                    self.match(SpanishSQLParser.QUE)


                self.state = 404
                self.match(SpanishSQLParser.CONTIENE)
                self.state = 405
                self.match(SpanishSQLParser.CADENA)
                pass

            elif la_ == 7:
                self.state = 407
                self.atributoSimple()
                self.state = 409
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==67:
                    self.state = 408
                    self.match(SpanishSQLParser.QUE)


                self.state = 411
                self.match(SpanishSQLParser.EMPIEZA)
                self.state = 412
                self.match(SpanishSQLParser.CON)
                self.state = 413
                self.match(SpanishSQLParser.CADENA)
                pass

            elif la_ == 8:
                self.state = 415
                self.atributoSimple()
                self.state = 417
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==67:
                    self.state = 416
                    self.match(SpanishSQLParser.QUE)


                self.state = 419
                self.match(SpanishSQLParser.TERMINA)
                self.state = 420
                self.match(SpanishSQLParser.CON)
                self.state = 421
                self.match(SpanishSQLParser.CADENA)
                pass

            elif la_ == 9:
                self.state = 423
                self.atributoSimple()
                self.state = 424
                self.match(SpanishSQLParser.COMO)
                self.state = 425
                self.match(SpanishSQLParser.CADENA)
                pass

            elif la_ == 10:
                self.state = 427
                self.match(SpanishSQLParser.NUMERO)
                self.state = 428
                self.atributoSimple()
                pass

            elif la_ == 11:
                self.state = 429
                self.atributoSimple()
                self.state = 430
                self.match(SpanishSQLParser.NUMERO)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OperadorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def O(self):
            return self.getToken(SpanishSQLParser.O, 0)

        def IGUAL(self):
            return self.getToken(SpanishSQLParser.IGUAL, 0)

        def MAYOR(self):
            return self.getToken(SpanishSQLParser.MAYOR, 0)

        def MENOR(self):
            return self.getToken(SpanishSQLParser.MENOR, 0)

        def A(self):
            return self.getToken(SpanishSQLParser.A, 0)

        def QUE(self):
            return self.getToken(SpanishSQLParser.QUE, 0)

        def MAS(self):
            return self.getToken(SpanishSQLParser.MAS, 0)

        def DE(self):
            return self.getToken(SpanishSQLParser.DE, 0)

        def MENOS(self):
            return self.getToken(SpanishSQLParser.MENOS, 0)

        def DISTINTO(self):
            return self.getToken(SpanishSQLParser.DISTINTO, 0)

        def DIFERENTE(self):
            return self.getToken(SpanishSQLParser.DIFERENTE, 0)

        def ANTES(self):
            return self.getToken(SpanishSQLParser.ANTES, 0)

        def DESPUES(self):
            return self.getToken(SpanishSQLParser.DESPUES, 0)

        def DESDE(self):
            return self.getToken(SpanishSQLParser.DESDE, 0)

        def HASTA(self):
            return self.getToken(SpanishSQLParser.HASTA, 0)

        def EN(self):
            return self.getToken(SpanishSQLParser.EN, 0)

        def GE(self):
            return self.getToken(SpanishSQLParser.GE, 0)

        def LE(self):
            return self.getToken(SpanishSQLParser.LE, 0)

        def NE(self):
            return self.getToken(SpanishSQLParser.NE, 0)

        def EQ(self):
            return self.getToken(SpanishSQLParser.EQ, 0)

        def GT(self):
            return self.getToken(SpanishSQLParser.GT, 0)

        def LT(self):
            return self.getToken(SpanishSQLParser.LT, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_operador

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOperador" ):
                listener.enterOperador(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOperador" ):
                listener.exitOperador(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOperador" ):
                return visitor.visitOperador(self)
            else:
                return visitor.visitChildren(self)




    def operador(self):

        localctx = SpanishSQLParser.OperadorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 44, self.RULE_operador)
        self._la = 0 # Token type
        try:
            self.state = 477
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,71,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 434
                _la = self._input.LA(1)
                if not(_la==79 or _la==80):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 435
                self.match(SpanishSQLParser.O)
                self.state = 436
                self.match(SpanishSQLParser.IGUAL)
                self.state = 438
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==65 or _la==67:
                    self.state = 437
                    _la = self._input.LA(1)
                    if not(_la==65 or _la==67):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 440
                self.match(SpanishSQLParser.MAYOR)
                self.state = 442
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==65 or _la==67:
                    self.state = 441
                    _la = self._input.LA(1)
                    if not(_la==65 or _la==67):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 444
                self.match(SpanishSQLParser.MENOR)
                self.state = 446
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==65 or _la==67:
                    self.state = 445
                    _la = self._input.LA(1)
                    if not(_la==65 or _la==67):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 448
                self.match(SpanishSQLParser.MAS)
                self.state = 450
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==62 or _la==67:
                    self.state = 449
                    _la = self._input.LA(1)
                    if not(_la==62 or _la==67):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 452
                self.match(SpanishSQLParser.MENOS)
                self.state = 454
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==62 or _la==67:
                    self.state = 453
                    _la = self._input.LA(1)
                    if not(_la==62 or _la==67):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 456
                self.match(SpanishSQLParser.IGUAL)
                self.state = 458
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==65:
                    self.state = 457
                    self.match(SpanishSQLParser.A)


                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 460
                _la = self._input.LA(1)
                if not(_la==82 or _la==83):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 462
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==62 or _la==65:
                    self.state = 461
                    _la = self._input.LA(1)
                    if not(_la==62 or _la==65):
                        self._errHandler.recoverInline(self)
                    else:
                        self._errHandler.reportMatch(self)
                        self.consume()


                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 464
                _la = self._input.LA(1)
                if not(_la==91 or _la==92):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 466
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==62:
                    self.state = 465
                    self.match(SpanishSQLParser.DE)


                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 468
                self.match(SpanishSQLParser.DESDE)
                pass

            elif la_ == 10:
                self.enterOuterAlt(localctx, 10)
                self.state = 469
                self.match(SpanishSQLParser.HASTA)
                pass

            elif la_ == 11:
                self.enterOuterAlt(localctx, 11)
                self.state = 470
                self.match(SpanishSQLParser.EN)
                pass

            elif la_ == 12:
                self.enterOuterAlt(localctx, 12)
                self.state = 471
                self.match(SpanishSQLParser.GE)
                pass

            elif la_ == 13:
                self.enterOuterAlt(localctx, 13)
                self.state = 472
                self.match(SpanishSQLParser.LE)
                pass

            elif la_ == 14:
                self.enterOuterAlt(localctx, 14)
                self.state = 473
                self.match(SpanishSQLParser.NE)
                pass

            elif la_ == 15:
                self.enterOuterAlt(localctx, 15)
                self.state = 474
                self.match(SpanishSQLParser.EQ)
                pass

            elif la_ == 16:
                self.enterOuterAlt(localctx, 16)
                self.state = 475
                self.match(SpanishSQLParser.GT)
                pass

            elif la_ == 17:
                self.enterOuterAlt(localctx, 17)
                self.state = 476
                self.match(SpanishSQLParser.LT)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ValorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMERO(self):
            return self.getToken(SpanishSQLParser.NUMERO, 0)

        def CADENA(self):
            return self.getToken(SpanishSQLParser.CADENA, 0)

        def identificador(self):
            return self.getTypedRuleContext(SpanishSQLParser.IdentificadorContext,0)


        def getRuleIndex(self):
            return SpanishSQLParser.RULE_valor

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterValor" ):
                listener.enterValor(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitValor" ):
                listener.exitValor(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitValor" ):
                return visitor.visitValor(self)
            else:
                return visitor.visitChildren(self)




    def valor(self):

        localctx = SpanishSQLParser.ValorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 46, self.RULE_valor)
        try:
            self.state = 482
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [130]:
                self.enterOuterAlt(localctx, 1)
                self.state = 479
                self.match(SpanishSQLParser.NUMERO)
                pass
            elif token in [131]:
                self.enterOuterAlt(localctx, 2)
                self.state = 480
                self.match(SpanishSQLParser.CADENA)
                pass
            elif token in [45, 106, 107, 108, 109, 110, 111, 118, 132]:
                self.enterOuterAlt(localctx, 3)
                self.state = 481
                self.identificador()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ClausulaAgrupacionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def POR(self):
            return self.getToken(SpanishSQLParser.POR, 0)

        def atributo(self):
            return self.getTypedRuleContext(SpanishSQLParser.AtributoContext,0)


        def determinante(self):
            return self.getTypedRuleContext(SpanishSQLParser.DeterminanteContext,0)


        def getRuleIndex(self):
            return SpanishSQLParser.RULE_clausulaAgrupacion

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterClausulaAgrupacion" ):
                listener.enterClausulaAgrupacion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitClausulaAgrupacion" ):
                listener.exitClausulaAgrupacion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitClausulaAgrupacion" ):
                return visitor.visitClausulaAgrupacion(self)
            else:
                return visitor.visitChildren(self)




    def clausulaAgrupacion(self):

        localctx = SpanishSQLParser.ClausulaAgrupacionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 48, self.RULE_clausulaAgrupacion)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 484
            self.match(SpanishSQLParser.POR)
            self.state = 486
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 4539628424389459968) != 0):
                self.state = 485
                self.determinante()


            self.state = 488
            self.atributo()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ClausulaOrdenContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def atributo(self):
            return self.getTypedRuleContext(SpanishSQLParser.AtributoContext,0)


        def ORDEN(self):
            return self.getToken(SpanishSQLParser.ORDEN, 0)

        def ORDENADO(self):
            return self.getToken(SpanishSQLParser.ORDENADO, 0)

        def ORDENADOS(self):
            return self.getToken(SpanishSQLParser.ORDENADOS, 0)

        def POR(self):
            return self.getToken(SpanishSQLParser.POR, 0)

        def ASCENDENTE(self):
            return self.getToken(SpanishSQLParser.ASCENDENTE, 0)

        def DESCENDENTE(self):
            return self.getToken(SpanishSQLParser.DESCENDENTE, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_clausulaOrden

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterClausulaOrden" ):
                listener.enterClausulaOrden(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitClausulaOrden" ):
                listener.exitClausulaOrden(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitClausulaOrden" ):
                return visitor.visitClausulaOrden(self)
            else:
                return visitor.visitChildren(self)




    def clausulaOrden(self):

        localctx = SpanishSQLParser.ClausulaOrdenContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_clausulaOrden)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 490
            _la = self._input.LA(1)
            if not(((((_la - 111)) & ~0x3f) == 0 and ((1 << (_la - 111)) & 7) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 492
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==71:
                self.state = 491
                self.match(SpanishSQLParser.POR)


            self.state = 494
            self.atributo()
            self.state = 496
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==114 or _la==115:
                self.state = 495
                _la = self._input.LA(1)
                if not(_la==114 or _la==115):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ClausulaLimiteContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def NUMERO(self):
            return self.getToken(SpanishSQLParser.NUMERO, 0)

        def LIMITE(self):
            return self.getToken(SpanishSQLParser.LIMITE, 0)

        def PRIMER(self):
            return self.getToken(SpanishSQLParser.PRIMER, 0)

        def PRIMEROS(self):
            return self.getToken(SpanishSQLParser.PRIMEROS, 0)

        def getRuleIndex(self):
            return SpanishSQLParser.RULE_clausulaLimite

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterClausulaLimite" ):
                listener.enterClausulaLimite(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitClausulaLimite" ):
                listener.exitClausulaLimite(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitClausulaLimite" ):
                return visitor.visitClausulaLimite(self)
            else:
                return visitor.visitChildren(self)




    def clausulaLimite(self):

        localctx = SpanishSQLParser.ClausulaLimiteContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_clausulaLimite)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 498
            _la = self._input.LA(1)
            if not(((((_la - 116)) & ~0x3f) == 0 and ((1 << (_la - 116)) & 7) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 499
            self.match(SpanishSQLParser.NUMERO)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





