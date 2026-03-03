# message → ascii bytes → hex → big integer then now i need to do big integer → hex → ascii bytes → message
# int → hex → bytes → decode can be directly done by long_to_bytes()

from Crypto.Util.number import *


cipher = 11515195063862318899931685488813747395775516287289682636499965282714637259206269


print(long_to_bytes(cipher).decode());


