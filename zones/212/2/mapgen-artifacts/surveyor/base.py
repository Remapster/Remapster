import json
B=[([140,165,265,221],"the north cave and the top of the northwest cave"),
([140,221,233,265],"the northwest cave and the middle cave"),
([247,221,265,243],"the south end of the north cave"),
([233,243,314,265],"the middle caves and the start of the way east"),
([280,238,314,243],"the northeast corner of the east middle cave"),
([187,265,200,270],"the south edge of the middle cave"),
([200,265,314,314.5],"the tunnels between the middle caves"),
([265,165,344,217],"the northeast cave"),
([291,217,344,232],"the south ends of the northeast cave")]
print(json.dumps([{"op":"cut","h":4,"box":b,"why":"ceiling (5 and more) over "+w+", floor about 0"} for b,w in B]))
