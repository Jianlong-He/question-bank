"""Authored challenge questions, keyed by the existing school-grade units.

Each record is prompt :: answer :: worked solution. The quiz builder supplies
IDs, timers and the Challenge label. These tasks extend routine worksheet
skills through reverse reasoning, constraints, comparisons or several steps.
"""

CHALLENGES = {}


def add(grade, unit, text):
    rows = [tuple(part.strip() for part in line.split(' :: '))
            for line in text.strip().splitlines() if line.strip()]
    assert len(rows) == 5 and all(len(row) == 3 for row in rows), (grade, unit)
    assert (grade, unit) not in CHALLENGES
    CHALLENGES[grade, unit] = rows


add(1, 1, """
I have 4 tens and some ones. My number is greater than 46 but less than 48. What is it? :: 47 :: Between 46 and 48 is 47, which has 4 tens and 7 ones.
Start at 36. Count forward by ten twice, then backward by one three times. Where do you finish? :: 53 :: 36, 46, 56; then 55, 54, 53.
Make the greatest two-digit number using 2 and 7 once each. How many tens does it have? :: 7 :: The greatest number is 72. Its tens digit is 7.
A number has 5 tens. Its ones digit is 2 more than its tens digit. What is the number? :: 57 :: The ones digit is 5 + 2 = 7, so the number is 57.
Mia counts by twos: 12, 14, 16. Leo counts by fives: 5, 10, 15. They each keep counting. What is the first number greater than 16 that both will say? :: 20 :: Mia next says 18, 20. Leo next says 20. The first shared number greater than 16 is 20.
""")
add(1, 2, """
There were some birds. Five flew away and then 3 arrived. Now there are 12. How many birds were there at first? :: 14 :: Before 3 arrived there were 12 - 3 = 9. Before 5 left there were 9 + 5 = 14.
Find the missing number: 8 + __ = 17 - 3. :: 6 :: 17 - 3 = 14, and 14 - 8 = 6.
Ben has 14 counters. He gives some to Ana. Now each has 7 counters. Ana had no counters before. How many did Ben give away? :: 7 :: Ben keeps 14 - 7 = 7 and gives Ana the other 7.
A box holds 20 crayons. It has 8 red crayons and 5 blue crayons. How many more crayons will fill the box? :: 7 :: There are 8 + 5 = 13 crayons. Another 20 - 13 = 7 will fill it.
Nia has 9 stickers. Tom has 4 fewer than Nia. How many stickers do they have altogether? :: 14 :: Tom has 9 - 4 = 5. Together they have 9 + 5 = 14.
""")
add(1, 3, """
A red ribbon is 8 blocks long. A blue ribbon is 3 blocks shorter. A green ribbon is 2 blocks longer than the blue one. How many blocks long is the green ribbon? :: 7 :: Blue is 8 - 3 = 5 blocks; green is 5 + 2 = 7 blocks.
Six children choose apples and 4 choose pears. Two children change from apples to pears. How many children now choose pears? :: 6 :: The pear group gains 2: 4 + 2 = 6.
A lesson begins at 2:00. It lasts one hour, followed by a half-hour break. What time does the break end? Write h:mm. :: 3:30 :: One hour after 2:00 is 3:00; half an hour later is 3:30.
Two triangles and one square are separate shapes. How many sides do they have altogether? :: 10 :: Each triangle has 3 sides and the square has 4: 3 + 3 + 4 = 10.
A paper strip is cut into 4 equal pieces. Two pieces together are 6 blocks long. How many blocks long was the whole strip? :: 12 :: Two pieces make half the strip. Both halves together measure 6 + 6 = 12 blocks.
""")
add(2, 1, """
Some children are on a bus. Four get off and 6 get on. Now there are 17. How many were on the bus at first? :: 15 :: Work backward: 17 - 6 + 4 = 15.
Find the number that makes both sides equal: 9 + __ = 18 - 2. :: 7 :: 18 - 2 = 16 and 16 - 9 = 7.
Ava has 8 beads. Bo has 3 more than Ava. How many beads do they have together? :: 19 :: Bo has 8 + 3 = 11; altogether 8 + 11 = 19.
There are 20 spaces on a tray. Six hold red blocks and 7 hold blue blocks. How many spaces are empty? :: 7 :: Occupied spaces: 6 + 7 = 13. Empty spaces: 20 - 13 = 7.
Lee had 16 cards. After giving away some and receiving 5, Lee has 14. How many cards did Lee give away? :: 7 :: Before receiving 5, Lee had 14 - 5 = 9; Lee gave away 16 - 9 = 7.
""")
add(2, 2, """
A number has 3 hundreds, 12 tens and 7 ones. What is 10 less than this number? :: 417 :: 300 + 120 + 7 = 427; 427 - 10 = 417.
Use 0, 4 and 7 once each to make the smallest three-digit even number. What is it? :: 470 :: The final digit must be 0 or 4. The smallest valid choices are 470 and 704, so choose 470.
A three-digit number has 6 hundreds. Its tens digit is 2 less than 6, and its ones digit is 3 more than its tens digit. What is it? :: 647 :: Tens digit: 6 - 2 = 4. Ones digit: 4 + 3 = 7. The number is 647.
What is the greatest whole number less than 500 that has a tens digit of 8 and an odd ones digit? :: 489 :: Use 4 hundreds, 8 tens and the greatest odd digit, 9.
Count by tens starting at 265. What is the first number you say that is greater than 300? :: 305 :: The next numbers are 275, 285, 295, 305. The first above 300 is 305.
""")
add(2, 3, """
A jar had some beads. After 28 were added and 19 were removed, it held 63. How many were there at first? :: 54 :: Work backward: 63 + 19 - 28 = 54.
Find the missing number: 47 + __ = 92 - 18. :: 27 :: 92 - 18 = 74, so the missing number is 74 - 47 = 27.
Lia has 36 cards. Omar has 8 fewer. How many more cards do they need altogether to have 80? :: 16 :: Omar has 28; together they have 64. They need 80 - 64 = 16.
A shop had 95 pencils. It sold 27 in the morning and some in the afternoon. There are 38 left. How many were sold in the afternoon? :: 30 :: After the morning there were 95 - 27 = 68; 68 - 38 = 30 were sold later.
Mina has 42 tokens and Jo has 28. Mina gives Jo 7 tokens. How many tokens does Mina now have more than Jo? :: 0 :: Mina has 42 - 7 = 35 and Jo has 28 + 7 = 35. The difference is 0.
""")
add(2, 4, """
A library had some books. It received 175 and lent out 268. Now 406 remain. How many did it have first? :: 499 :: Undo the changes: 406 + 268 - 175 = 499.
Find the missing number: 386 + __ = 900 - 247. :: 267 :: 900 - 247 = 653; 653 - 386 = 267.
Three classes collect 248, 176 and 259 cans. How many more cans do they need to reach 800? :: 117 :: They collect 248 + 176 + 259 = 683. They need 800 - 683 = 117.
A warehouse has 725 boxes. It sends 186 to one shop and 239 to another, then receives 157. How many boxes are there now? :: 457 :: 725 - 186 - 239 + 157 = 457.
One school collected 438 bottles. Another collected 175 fewer. How many bottles did both schools collect altogether? :: 701 :: The second collected 438 - 175 = 263. Total: 438 + 263 = 701.
""")
add(2, 5, """
You pay 100 cents for a 35-cent pencil and a 28-cent eraser. How many cents change should you get? :: 37 :: Cost: 35 + 28 = 63 cents. Change: 100 - 63 = 37 cents.
You have 3 quarters and 2 dimes. A toy costs 80 cents. How many cents will remain after buying it? :: 15 :: The coins total 75 + 20 = 95 cents. 95 - 80 = 15 cents remain.
At 3:35, a game begins. It lasts 20 minutes, then cleanup takes 10 minutes. When does cleanup finish? Write h:mm. :: 4:05 :: The game ends at 3:55. Ten more minutes gives 4:05.
A bus leaves at 9:10. You need 15 minutes to walk to the stop and must arrive 5 minutes early. When should you leave? Write h:mm. :: 8:50 :: Arrive by 9:05; subtract 15 minutes to get 8:50.
You have exactly 65 cents using only quarters and dimes. You have 5 coins. How many are quarters? :: 1 :: Five dimes give 50 cents. Replacing one dime with a quarter adds 15 cents, making 65.
""")
add(2, 6, """
A ribbon is 90 cm long. Two pieces measuring 28 cm and 35 cm are cut off. How many centimetres remain? :: 27 :: 28 + 35 = 63 cm are cut off. 90 - 63 = 27 cm remain.
A pencil measures 6 equal paperclips or 18 cm. A marker measures 4 of the same paperclips. How many centimetres long is the marker? :: 12 :: Each paperclip is 3 cm long because 3 + 3 + 3 + 3 + 3 + 3 = 18. Four measure 12 cm.
A toy starts at the 14 cm mark on a ruler and ends at the 39 cm mark. A second toy is 8 cm shorter. How long is the second toy in centimetres? :: 17 :: First length: 39 - 14 = 25 cm. Second: 25 - 8 = 17 cm.
Sam walks 38 m to a tree, then 27 m farther to a gate. He walks back 19 m along the same path. How far is he from his start in metres? :: 46 :: 38 + 27 - 19 = 46 m.
Two ropes total 83 cm. One is 47 cm long. How many centimetres longer is it than the other rope? :: 11 :: The other rope is 83 - 47 = 36 cm. Difference: 47 - 36 = 11 cm.
""")
add(2, 7, """
A picture graph uses one star for 2 books. Monday has 4 stars and Tuesday has 6 stars. How many more books were read Tuesday? :: 4 :: Tuesday has 2 more stars; 2 + 2 = 4 more books.
A pet survey has 12 votes for cats, 9 for dogs and 7 for fish. How many more votes did cats and fish together receive than dogs? :: 10 :: Cats and fish: 12 + 7 = 19. Difference: 19 - 9 = 10.
A chart shows 8 red cars, 6 blue cars and some white cars. There are 23 cars altogether. How many are white? :: 9 :: Red and blue total 14; 23 - 14 = 9 are white.
A line plot has 3 marks at 4 cm, 5 marks at 5 cm and 2 marks at 6 cm. Each mark is one pencil. How many more pencils are at least 5 cm long than are shorter than 5 cm? :: 4 :: At least 5 cm: 5 + 2 = 7 pencils. Shorter: 3. Difference: 7 - 3 = 4.
A survey has 14 votes for apples and 8 for pears. How many apple voters must switch to pears to make the two groups equal? :: 3 :: The gap is 6. Each switch reduces it by 2. Three switches give 11 votes each.
""")
add(2, 8, """
There are two triangles and two quadrilaterals, all separate. How many sides are there altogether? :: 14 :: Two triangles have 6 sides and two quadrilaterals have 8. Total: 14.
A rectangle is tiled with 3 rows of 4 equal squares. One whole row is removed. How many squares remain? :: 8 :: Two rows remain, with 4 + 4 = 8 squares.
Two equal pizzas are each cut into fourths. Five pieces are eaten. How many fourth-sized pieces remain? :: 3 :: There are 4 + 4 = 8 pieces. 8 - 5 = 3 remain.
Half a pizza is cut into 2 equal pieces. Each new piece is what fraction of the original whole pizza? Write a fraction. :: 1/4 :: Splitting each half into two would make four equal pieces in the whole. Each is 1/4.
A rectangle has 4 rows of equal squares. There are 20 squares in all. How many squares are in two rows? :: 10 :: Each row has 5 squares; two rows have 5 + 5 = 10.
""")
add(3, 1, """
There are 6 bags with 4 apples each and 3 loose apples. How many apples are there altogether? :: 27 :: 6 × 4 + 3 = 24 + 3 = 27.
One display has 4 rows of 6 shells. Another has 3 rows of 7 shells. How many more shells are in the first display? :: 3 :: 4 × 6 - 3 × 7 = 24 - 21 = 3.
There are 5 plates with 3 biscuits each. One biscuit is added to every plate. How many biscuits are there now? :: 20 :: Each plate now holds 4 biscuits. 5 × 4 = 20.
Seven children each have 2 red counters and 3 blue counters. How many counters do they have in all? :: 35 :: Each has 2 + 3 = 5 counters. 7 × 5 = 35.
Four equal groups contain 28 beads. Two more groups of the same size are added. How many beads are there now? :: 42 :: Each group has 7 beads. Six groups contain 6 × 7 = 42.
""")
add(3, 2, """
Find the missing number: 7 × __ = 6 × 8 + 8. :: 8 :: 6 × 8 + 8 = 56; 7 × 8 = 56.
A class makes 8 rows of 7 tiles. It removes 2 tiles from every row. How many tiles remain? :: 40 :: Each row retains 7 - 2 = 5 tiles. 8 × 5 = 40.
Nine boxes each hold 6 crayons. Six boxes each hold 8 crayons. How many more crayons are in the nine boxes? :: 6 :: 9 × 6 - 6 × 8 = 54 - 48 = 6.
Use 7 × 8 = 56 to find 7 × 18 without multiplying 7 by 18 directly. What is the product? :: 126 :: Split 18 into 10 + 8: 7 × 10 + 7 × 8 = 70 + 56 = 126.
A shop has 7 packs of 9 balloons. It sells 8 packs of 6 balloons. How many balloons remain? :: 15 :: Start with 63 balloons and sell 48. 63 - 48 = 15.
""")
add(3, 3, """
A whole number rounds to 460 to the nearest ten. What is the greatest possible number? :: 464 :: The whole numbers 455 through 464 round to 460; 465 rounds to 470.
A library has 708 books after receiving 169 books and lending 245. How many books did it have initially? :: 784 :: Undo the changes: 708 + 245 - 169 = 784.
Estimate 487 + 356 by rounding each number to the nearest hundred. How much greater is the estimate than the exact sum? :: 57 :: Estimate: 500 + 400 = 900. Exact: 843. Difference: 57.
Use 2, 5 and 8 once each to make the greatest and smallest three-digit numbers. What is their difference? :: 594 :: Greatest: 852. Smallest: 258. Difference: 852 - 258 = 594.
Find the missing number: 643 - __ = 278 + 156. :: 209 :: 278 + 156 = 434; 643 - 434 = 209.
""")
add(3, 4, """
A teacher has 42 pencils. She keeps 6 and shares the rest equally among 4 tables. How many pencils does each table get? :: 9 :: (42 - 6) ÷ 4 = 36 ÷ 4 = 9.
There are 48 beads in 6 equal bags. Three bags are used. How many beads remain? :: 24 :: Each bag holds 8 beads; the remaining 3 bags hold 24.
Find the missing number: __ ÷ 7 = 54 ÷ 6. :: 63 :: 54 ÷ 6 = 9. The missing dividend is 9 × 7 = 63.
There are 36 children. Teams have 4 children each. Three teams share each playing field. How many fields are needed? :: 3 :: There are 36 ÷ 4 = 9 teams. 9 ÷ 3 = 3 fields.
Four children equally share some stickers. Each gets 7 stickers and 3 stickers are left over. How many stickers were there? :: 31 :: Four groups of 7 use 28; including the 3 left over gives 31.
""")
add(3, 5, """
A strip is divided into 12 equal parts. Three are red and 4 are blue. What fraction is neither red nor blue? :: 5/12 :: There are 12 - 3 - 4 = 5 uncoloured parts out of 12.
On a number line, each jump is 1/8. Start at 3/8 and make 6 jumps right. Where do you land? :: 9/8 :: Add six eighths to three eighths: 3/8 + 6/8 = 9/8.
Two identical cakes are each cut into sixths. Seven pieces are eaten. What fraction of one cake remains altogether? :: 5/6 :: There were 12 sixths. 12 - 7 = 5 sixths remain.
A whole is divided into equal parts. Five parts make 5/9 of the whole. How many more parts are needed to make 2 wholes? :: 13 :: Two wholes contain 18 ninths. Another 18 - 5 = 13 parts are needed.
A ribbon has 8 equal sections. Half the sections are red and one section is blue. What fraction of the ribbon is neither colour? :: 3/8 :: Half of 8 is 4. There are 8 - 4 - 1 = 3 uncoloured sections, or 3/8.
""")
add(3, 6, """
Find the numerator: __/12 is equal to 2/3. :: 8 :: Multiply numerator and denominator of 2/3 by 4 to obtain 8/12.
What whole-number numerator makes __/8 greater than 1/2 but less than 3/4? :: 5 :: 1/2 = 4/8 and 3/4 = 6/8. Only 5/8 is strictly between them.
Two equal ribbons are coloured: 3/4 of one and 5/8 of the other. How many eighths more of the first ribbon are coloured? :: 1 :: 3/4 = 6/8; 6/8 is one eighth more than 5/8.
A fraction equals 1/2. Its numerator and denominator add to 12. What is its denominator? :: 8 :: The denominator is twice the numerator. 4 + 8 = 12, so the fraction is 4/8.
Which fraction is closest to 1: 5/6, 7/8 or 3/4? Write the fraction. :: 7/8 :: The gaps to 1 are 1/6, 1/8 and 1/4. The smallest gap is 1/8.
""")
add(3, 7, """
A school has 8 boxes of 30 pencils. It gives 60 pencils away and shares the rest equally among 6 classes. How many pencils per class? :: 30 :: (8 × 30 - 60) ÷ 6 = 180 ÷ 6 = 30.
Find the missing number: 9 × __ = 360 ÷ 5. :: 8 :: 360 ÷ 5 = 72; 72 ÷ 9 = 8.
Six teams each collect 40 cans. The cans are packed into bags of 8. How many bags are filled? :: 30 :: 6 × 40 = 240 cans; 240 ÷ 8 = 30 bags.
There are 7 trays of 8 muffins. After some muffins are sold, 24 remain. How many groups of 4 muffins were sold? :: 8 :: 56 - 24 = 32 muffins were sold; 32 ÷ 4 = 8 groups.
A baker fills 9 boxes equally from 270 biscuits. Each box is then split into 5 equal gift bags. How many biscuits go in each gift bag? :: 6 :: 270 ÷ 9 = 30 per box; 30 ÷ 5 = 6 per gift bag.
""")
add(3, 8, """
A pattern starts at 4 and adds 6 each time. What is its eighth term? :: 46 :: Seven additions follow the first term: 4 + 7 × 6 = 46.
Evaluate 6 × (18 - 11) + 24 ÷ 3. :: 50 :: Parentheses give 7; then 42 + 8 = 50.
Four boxes each hold 9 balls. Six balls are lost. The rest are shared equally by 5 teams. How many balls per team? :: 6 :: (4 × 9 - 6) ÷ 5 = 30 ÷ 5 = 6.
A pattern repeats add 3, then multiply by 2. It begins 2, 5, 10, 13. What is its seventh term? :: 58 :: Continue with 26, 29, 58. The seventh term is 58.
Find the smallest positive whole number that is odd and makes 6 × __ greater than 30. :: 7 :: The missing number must exceed 5. The smallest odd number above 5 is 7.
""")
add(3, 9, """
Three separate shapes have 13 sides altogether. Two are quadrilaterals. How many sides does the third shape have? :: 5 :: The two quadrilaterals have 4 + 4 = 8 sides. The third has 13 - 8 = 5 sides.
A collection has 4 separate shapes, all triangles or quadrilaterals. They have 15 sides altogether. How many are quadrilaterals? :: 3 :: Four triangles would have 12 sides. Each quadrilateral adds one extra side, so 15 - 12 = 3 shapes are quadrilaterals.
There are 5 separate quadrilaterals. Two are replaced with triangles. How many sides do all the shapes have now? :: 18 :: Three quadrilaterals have 12 sides; two triangles have 6. Total: 18.
Every shape in a group has two pairs of parallel sides. Which shape cannot belong? Choices: A) square | B) rectangle | C) triangle | D) rhombus Answer with the letter only. :: C :: A triangle has no pair of parallel sides. Each of the other shapes has two pairs.
A shape is both a rectangle and a rhombus. How many right angles must it have? :: 4 :: Being a rectangle guarantees four right angles. Being a rhombus also guarantees equal sides, so it is a square.
""")
add(3, 10, """
An 8 cm by 7 cm rectangle has a 3 cm by 4 cm corner cut out. What area remains in square centimetres? :: 44 :: 8 × 7 - 3 × 4 = 56 - 12 = 44.
A rectangle has area 48 square units and width 6 units. Its length grows by 3 units. What is its new area? :: 66 :: Original length: 48 ÷ 6 = 8. New area: (8 + 3) × 6 = 66.
Two non-overlapping rectangles form one region. One is 4 m by 6 m. The total area is 54 square metres. The other rectangle is 5 m wide. How long is it in metres? :: 6 :: The other area is 54 - 24 = 30. Its length is 30 ÷ 5 = 6.
A 9 cm by 6 cm rectangle is covered by tiles of area 3 square centimetres, without gaps or overlaps. How many tiles are needed? :: 18 :: The rectangle has area 54 square centimetres. 54 ÷ 3 = 18 tiles.
A square has side 7 m. A rectangle has width 5 m and area 6 square metres larger than the square. What is the rectangle's length in metres? :: 11 :: Square area: 49. Rectangle area: 55. Length: 55 ÷ 5 = 11.
""")
add(3, 11, """
A rectangle has perimeter 34 cm and length 11 cm. What is its width in centimetres? :: 6 :: Length plus width is 34 ÷ 2 = 17. Width: 17 - 11 = 6.
A square and a rectangle have the same perimeter. The square's side is 6 m. The rectangle's length is 8 m. What is its width in metres? :: 4 :: The perimeter is 24 m. Half is 12 m, so the width is 12 - 8 = 4 m.
A triangular garden has perimeter 40 m. Two equal sides are 13 m each. What is the third side in metres? :: 14 :: 40 - 13 - 13 = 14 m.
A rectangular garden is 9 m long and 6 m wide. A 3 m opening is left in its fence. How many metres of fencing are needed? :: 27 :: Full perimeter: 2 × (9 + 6) = 30 m. Subtract the 3 m opening to get 27 m.
A rectangle has area 42 square centimetres and width 6 cm. What is its perimeter in centimetres? :: 26 :: Length: 42 ÷ 6 = 7 cm. Perimeter: 2 × (7 + 6) = 26 cm.
""")
add(3, 12, """
A film starts at 2:45 p.m. and lasts 1 hour 35 minutes. Cleanup takes 15 more minutes. When does cleanup end? Write h:mm p.m. :: 4:35 p.m. :: The film ends at 4:20 p.m.; 15 more minutes gives 4:35 p.m.
Practice begins at 5:10 p.m. You need 25 minutes to travel and 15 minutes to change before practice. When must you leave? Write h:mm p.m. :: 4:30 p.m. :: Subtract 40 minutes from 5:10 p.m. to get 4:30 p.m.
A lesson runs from 9:35 a.m. to 11:05 a.m., including a 20-minute break. How many minutes are spent learning? :: 70 :: Elapsed time is 90 minutes. 90 - 20 = 70 minutes of learning.
A bus trip takes 48 minutes. It arrives at 10:12 a.m. What time did it leave? Write h:mm a.m. :: 9:24 a.m. :: Subtract 12 minutes to reach 10:00, then 36 more to reach 9:24.
Three games each last 18 minutes. There are two 7-minute breaks between games. How many minutes does the whole event take? :: 68 :: Games take 3 × 18 = 54 minutes; breaks take 14. Total: 68.
""")
add(3, 13, """
A 2 L jug contains 1500 mL of juice. Three 200 mL cups are poured out. How many millilitres are needed to fill the jug completely? :: 1100 :: 1500 - 600 = 900 mL remain. Filling to 2000 mL needs 1100 mL.
A parcel has mass 3 kg. After a 750 g item is removed, what is its mass in grams? :: 2250 :: 3 kg = 3000 g. 3000 - 750 = 2250 g.
Four bags each contain 250 g of rice. Another bag contains 600 g. How many grams are there altogether? :: 1600 :: 4 × 250 + 600 = 1000 + 600 = 1600 g.
A bottle holds 900 mL. Three equal cups are filled and 150 mL remains. How many millilitres went into each cup? :: 250 :: 900 - 150 = 750 mL was poured. 750 ÷ 3 = 250 mL per cup.
Two boxes together weigh 1 kg. One weighs 375 g. How much heavier is the other box in grams? :: 250 :: Other box: 1000 - 375 = 625 g. Difference: 625 - 375 = 250 g.
""")
add(3, 14, """
A picture graph uses one symbol for 5 books. Class A has 7 symbols and Class B has 4. How many more books does A have? :: 15 :: Difference: (7 - 4) × 5 = 15 books.
A line plot has 2 marks at 3 cm, 4 at 4 cm and 3 at 5 cm. Each mark is one ribbon. What is the total ribbon length in centimetres? :: 37 :: 2 × 3 + 4 × 4 + 3 × 5 = 6 + 16 + 15 = 37.
In a survey, 18 choose soccer and 12 choose swimming. Some choose cycling. There are 45 votes in total, one per person. How many choose cycling? :: 15 :: 45 - 18 - 12 = 15.
A chart lists 24 apples, 18 pears and 30 oranges. Six apples and 9 oranges are sold. How many fruits remain? :: 57 :: Start with 24 + 18 + 30 = 72 fruits; subtract 15 to get 57.
A graph records 8 books on Monday, 13 on Tuesday and 9 on Wednesday. How many books on Thursday would make a four-day total of 50? :: 20 :: The first three days total 30. Thursday needs 50 - 30 = 20.
""")
add(4, 1, """
Use 0, 2, 5, 7 and 9 once each to make the smallest five-digit number greater than 50000. :: 50279 :: The first digit must be 5 for the smallest qualifying number. Arrange the remaining digits as 0, 2, 7, 9.
What number is 4 ten-thousands plus 17 thousands plus 23 hundreds? :: 59300 :: 40000 + 17000 + 2300 = 59300.
In 70707, how many times as great is the value of the leftmost 7 as the value of the middle 7? :: 100 :: The values are 70000 and 700. Their ratio is 100.
A five-digit number has 6 ten-thousands and 8 hundreds. Its other digits are zero. Subtract 10 hundreds. What is the result? :: 59800 :: The number is 60800. Subtract 1000 to get 59800.
Use 1, 3, 6 and 8 once each. What is the greatest four-digit number with a hundreds digit of 3? :: 8361 :: Keep 3 in the hundreds place. Put the largest remaining digit, 8, first, then 6 and 1.
""")
add(4, 2, """
A town has 68425 people after 2758 arrive and 3916 leave. What was its population before these changes? :: 69583 :: Work backward: 68425 + 3916 - 2758 = 69583.
What is the difference between the greatest and smallest whole numbers that round to 48000 to the nearest thousand? :: 999 :: The interval is 47500 through 48499. Difference: 48499 - 47500 = 999.
Estimate 28476 + 36758 by rounding both numbers to the nearest thousand. How much less is the estimate than the exact sum? :: 234 :: The estimate is 28000 + 37000 = 65000. The exact sum is 65234, which is 234 greater.
A charity's goal is 100000 dollars. It raises 28765, 36948 and 17986 dollars. How many more dollars are needed? :: 16301 :: The total raised is 83699. 100000 - 83699 = 16301.
Find the missing number: 85000 - __ = 27865 + 18479. :: 38656 :: The right side is 46344. 85000 - 46344 = 38656.
""")
add(4, 3, """
A factory makes 248 parts each hour for 7 hours. It discards 96 faulty parts. How many good parts remain? :: 1640 :: 248 × 7 = 1736; 1736 - 96 = 1640.
A school buys 6 boxes of 135 pencils and 4 boxes of 128 pencils. How many pencils are bought in all? :: 1322 :: 6 × 135 + 4 × 128 = 810 + 512 = 1322.
Find the missing digit: 3_7 × 4 = 1388. :: 4 :: 1388 ÷ 4 = 347, so the tens digit is 4.
A printer makes 397 pages per hour for 8 hours. Estimating at 400 pages per hour, by how many pages is the total overestimated? :: 24 :: The estimate adds 3 pages per hour for 8 hours: 3 × 8 = 24.
One trip carries 186 passengers. Seven full trips are made. An eighth trip has 49 fewer passengers than a full trip. How many passengers travel altogether? :: 1439 :: Eight full trips would carry 1488. Subtract 49 to obtain 1439.
""")
add(4, 4, """
A theatre has 24 rows of 18 seats. A group reserves 175 seats. How many seats remain? :: 257 :: 24 × 18 = 432 seats; 432 - 175 = 257.
A store orders 36 boxes of 24 pencils and 18 boxes of 36 pencils. How many pencils are ordered? :: 1512 :: 36 × 24 + 18 × 36 = 864 + 648 = 1512.
Find the missing two-digit factor: __ × 27 = 918. :: 34 :: 27 × 30 = 810 and 27 × 4 = 108. Their sum is 918.
A rectangular field is 38 m by 27 m. Its length increases by 12 m while its width stays 27 m. How many square metres are added? :: 324 :: The added strip is 12 m by 27 m: 12 × 27 = 324.
A shop earns 28 dollars on each of 35 items sold. It pays 12 dollars per item to buy them. What is its total profit in dollars? :: 560 :: Profit per item: 28 - 12 = 16. Total profit: 35 × 16 = 560.
""")
add(4, 5, """
There are 173 students travelling in vans that seat 8 students each. What is the fewest vans needed? :: 22 :: 173 ÷ 8 = 21 remainder 5. The remaining students need one more van.
A number divided by 7 gives quotient 48 and remainder 5. What is the number? :: 341 :: Dividend = 7 × 48 + 5 = 341.
A factory packs 936 toys equally into 8 crates. Three crates are sent away. How many toys remain? :: 585 :: Each crate holds 117 toys; the remaining 5 hold 585.
Six boxes each contain 125 beads. The beads are repacked into bags of 8. How many full bags can be made? :: 93 :: There are 750 beads. 750 ÷ 8 = 93 remainder 6, so 93 full bags.
A school shares 864 sheets equally among 6 classes. Each class uses 39 sheets. How many sheets does each class have left? :: 105 :: 864 ÷ 6 = 144; 144 - 39 = 105.
""")
add(4, 6, """
What is the smallest number greater than 50 that is a multiple of both 6 and 8? :: 72 :: Common multiples are multiples of 24. The first greater than 50 is 72.
Two bells ring every 6 minutes and every 9 minutes. They ring together at 10:00. How many minutes later will they first ring together? :: 18 :: The least common multiple of 6 and 9 is 18.
What number between 40 and 60 is divisible by 7 but not by 2, 3 or 5? :: 49 :: Multiples of 7 in that interval are 42, 49 and 56. Only 49 passes all the restrictions.
There are 24 red beads and 36 blue beads. Make the greatest possible number of identical bags using all beads. How many beads go in each bag? :: 5 :: The greatest common factor is 12 bags. Each has 2 red and 3 blue beads, or 5 total.
A pattern starts at 7 and adds 4 each time. What is the twelfth term? :: 51 :: There are eleven increments: 7 + 11 × 4 = 51.
""")
add(4, 7, """
What is the smallest whole-number numerator that makes __/12 greater than 2/3? :: 9 :: 2/3 = 8/12. The next numerator is 9.
A fraction equal to 3/5 has numerator and denominator adding to 40. What is its numerator? :: 15 :: The ratio has 8 parts; 40 ÷ 8 = 5. Numerator: 3 × 5 = 15.
Which is larger, 7/12 or 5/8? Write the larger fraction. :: 5/8 :: With denominator 24, they are 14/24 and 15/24. Thus 5/8 is larger.
Find the missing denominator: 18/__ = 3/7. :: 42 :: The numerator is multiplied by 6, so the denominator is 7 × 6 = 42.
What is the least common denominator of 5/6, 7/8 and 1/4? :: 24 :: The least common multiple of 6, 8 and 4 is 24.
""")
add(4, 8, """
A ribbon is 5 1/8 m long. Pieces of 1 5/8 m and 2 3/8 m are removed. How many metres remain? Give a mixed number. :: 1 1/8 :: In eighths: 41/8 - 13/8 - 19/8 = 9/8 = 1 1/8.
Find the missing fraction: __ + 7/10 = 1 3/10 + 4/10. Give a whole number. :: 1 :: The right side is 17/10. Subtract 7/10 to get 10/10 = 1.
Three fractions with denominator 12 add to 1. Their numerators are 3, 4 and a missing number. What is the missing numerator? :: 5 :: The numerators must total 12, so 12 - 3 - 4 = 5.
A tank is 9/10 full. After 35/100 of its full capacity is used, what fraction of the tank is still full? Simplify. :: 11/20 :: 90/100 - 35/100 = 55/100 = 11/20.
One runner runs 2 7/9 km and then 1 5/9 km. Another runs 3 8/9 km. How much farther does the first run in kilometres? Give a simplified fraction. :: 4/9 :: The first runs 25/9 + 14/9 = 39/9 km, and the second runs 35/9 km. Difference: 4/9 km.
""")
add(4, 9, """
A recipe uses 3/8 cup of oil per batch. Five batches are made. How much oil remains from 2 cups? Give a simplified fraction in cups. :: 1/8 :: Five batches use 15/8 cups. 2 - 15/8 = 1/8 cup remains.
A runner runs 2 3/4 km each day for 4 days. How many more kilometres are needed to reach 15 km? :: 4 :: 4 × 2 3/4 = 11 km. 15 - 11 = 4 km.
Six ribbons are each 5/6 m long. They are joined without overlap. A 1 1/2 m piece is cut off. How many metres remain? Give a mixed number. :: 3 1/2 :: Total length: 6 × 5/6 = 5 m. 5 - 1 1/2 = 3 1/2 m.
Find the whole number n: n × 3/7 = 2 4/7. :: 6 :: 2 4/7 = 18/7, so n × 3 = 18 and n = 6.
Three packages weigh 1 2/5 kg each and two weigh 4/5 kg each. What is the total mass in kilograms? Give a mixed number. :: 5 4/5 :: 3 × 7/5 + 2 × 4/5 = 29/5 = 5 4/5 kg.
""")
add(4, 10, """
A number has 3 ones, 14 tenths and 8 hundredths. Write it as a decimal. :: 4.48 :: 3 + 1.4 + 0.08 = 4.48.
What decimal is exactly halfway between 0.46 and 0.54? :: 0.5 :: There are 8 hundredths between them. Add 4 hundredths to 0.46 to get 0.50.
Use 2, 5 and 7 once each to make the greatest number less than 6, with one digit before and two after the decimal point. :: 5.72 :: Use 5 as the whole-number digit, then 7 tenths and 2 hundredths.
A runner travels 65/100 km and then 3/10 km. How much farther is needed for 1 km? Give a decimal in kilometres. :: 0.05 :: 65/100 + 30/100 = 95/100. The gap is 5/100 = 0.05 km.
How many hundredths must be added to 2.87 to make 3.2? :: 33 :: 3.20 - 2.87 = 0.33, or 33 hundredths.
""")
add(4, 11, """
Four distinct lines lie in a plane. Lines m and n are each perpendicular to p. Line q is parallel to p. How many pairs of these four lines are parallel? :: 2 :: Lines m and n are parallel because both are perpendicular to p. Lines p and q are also parallel. All other pairs are perpendicular, giving 2 parallel pairs.
A triangle has two equal sides and one right angle. What is each of its other angles in degrees? :: 45 :: The other two equal angles total 90 degrees, so each is 45 degrees.
Which extra fact guarantees that a rectangle is a square? Choices: A) opposite sides are equal | B) it has four corners | C) two adjacent sides are equal | D) opposite sides are parallel Answer with the letter only. :: C :: Rectangles already have equal opposite sides. Equal adjacent sides force all four sides to be equal.
A non-square rectangle has 2 lines of symmetry and a square has 4. How many lines of symmetry do 3 such rectangles and 2 squares have altogether? :: 14 :: 3 × 2 + 2 × 4 = 6 + 8 = 14.
Five points lie in a plane with no three on a line. Join every pair once. How many distinct line segments are drawn? :: 10 :: Count new connections from successive points: 4 + 3 + 2 + 1 = 10.
""")
add(4, 12, """
Three adjacent angles form a straight angle. Two measure 48° and 67°. What is the third in degrees? :: 65 :: A straight angle is 180°. 180 - 48 - 67 = 65°.
Four angles around a point measure 90°, 125°, 85° and a missing angle. Find the missing angle in degrees. :: 60 :: Angles around a point total 360°. 360 - 90 - 125 - 85 = 60°.
A robot turns 75° clockwise, then 110° clockwise, then 40° counterclockwise. What is its net clockwise turn in degrees? :: 145 :: 75 + 110 - 40 = 145° clockwise.
A right angle is split into two angles. One is 24° larger than the other. What is the smaller angle in degrees? :: 33 :: Remove the 24° difference from 90°, then halve: (90 - 24) ÷ 2 = 33°.
An angle is three equal turns of 35°. How many more degrees make it a straight angle? :: 75 :: The angle is 3 × 35 = 105°. It needs 180 - 105 = 75°.
""")
add(4, 13, """
A rectangle has perimeter 36 m. Its length is 4 m greater than its width. What is its area in square metres? :: 77 :: Length + width = 18. Width is (18 - 4) ÷ 2 = 7 and length is 11. Area: 77.
A rectangle has area 96 square centimetres and width 8 cm. What is its perimeter in centimetres? :: 40 :: Length: 96 ÷ 8 = 12. Perimeter: 2 × (12 + 8) = 40.
A square and a rectangle have perimeter 32 m. The rectangle is 10 m long. How much greater is the square's area in square metres? :: 4 :: Square side: 8, area: 64. Rectangle width: 6, area: 60. Difference: 4.
A 12 m by 8 m garden has a 2 m-wide path inside all four edges. What is the area of the central planting region in square metres? :: 32 :: Subtract 4 m from each dimension: 8 m by 4 m. Area: 32.
Among rectangles with whole-number sides and perimeter 20 cm, what is the greatest area in square centimetres? :: 25 :: Side pairs sum to 10. Products 1×9, 2×8, 3×7, 4×6, 5×5 have maximum 25.
""")
add(4, 14, """
A 3 L jug loses 450 mL. The rest is shared equally among 5 bottles. How many millilitres go in each bottle? :: 510 :: (3000 - 450) ÷ 5 = 2550 ÷ 5 = 510 mL.
A parcel weighs 2 kg 350 g. Another weighs 875 g less. What is their combined mass in grams? :: 3825 :: The second is 2350 - 875 = 1475 g. Total: 2350 + 1475 = 3825 g.
A 5 m rope is cut into as many full 65 cm pieces as possible. How many centimetres are left over? :: 45 :: 5 m = 500 cm. Seven pieces use 455 cm; 45 cm remain.
A journey starts at 10:45 a.m., lasts 2 hours 35 minutes and includes an additional 20-minute stop. When does it end? Write h:mm p.m. :: 1:40 p.m. :: Total time is 2 hours 55 minutes. Adding it to 10:45 a.m. gives 1:40 p.m.
You buy 3 notebooks at 2 dollars 75 cents each and pay 10 dollars. How many cents change do you receive? :: 175 :: Cost: 3 × 275 = 825 cents. Change: 1000 - 825 = 175 cents.
""")
add(5, 1, """
What is the greatest decimal with exactly three decimal places that rounds to 4.6 to the nearest tenth? :: 4.649 :: Values from 4.550 through 4.649 round to 4.6; 4.650 rounds to 4.7.
Use 0, 3, 5 and 8 once each to form the smallest number greater than 5 with one digit before and three after the decimal point. :: 5.038 :: Choose 5 as the whole-number digit, then arrange the remaining digits as 0, 3, 8.
A number has 2 ones, 15 tenths and 24 thousandths. Write it as a decimal. :: 3.524 :: 2 + 1.5 + 0.024 = 3.524.
In 6.606, how many times as great is the value of the leftmost 6 as the rightmost 6? :: 1000 :: Their values are 6 and 0.006; 6 ÷ 0.006 = 1000.
What decimal is exactly halfway between 2.345 and 2.355? :: 2.35 :: Their difference is 0.010. Add half, 0.005, to 2.345 to get 2.350.
""")
add(5, 2, """
Three parcels weigh 2.785 kg, 0.96 kg and 3.408 kg. What is their total mass in kilograms? :: 7.153 :: Align decimal places: 2.785 + 0.960 + 3.408 = 7.153.
A tank contains 12.45 L. Two pours add 3.875 L and 0.68 L. What is the new amount in litres? :: 17.005 :: 12.450 + 3.875 + 0.680 = 17.005.
Find the missing addend: 3.76 + __ + 2.895 = 10. :: 3.345 :: Known addends total 6.655. The missing addend is 10 - 6.655 = 3.345.
Round 4.46 and 3.46 separately to the nearest whole number, then add. How much less is that estimate than the exact sum? :: 0.92 :: Estimate: 4 + 3 = 7. Exact sum: 7.92. Difference: 0.92.
Nia walks 1.275 km. Bo walks 0.48 km farther than Nia. How far do they walk altogether in kilometres? :: 3.03 :: Bo walks 1.755 km. Together: 1.275 + 1.755 = 3.030 km.
""")
add(5, 3, """
A 10 m ribbon loses pieces of 2.785 m and 3.96 m. How many metres remain? :: 3.255 :: 10 - 2.785 - 3.960 = 3.255.
Find x: 8.4 - x = 2.875 + 1.65. :: 3.875 :: The right side is 4.525. Thus x = 8.400 - 4.525 = 3.875.
A parcel weighs 7.205 kg including a 0.875 kg box. Another unpacked item weighs 5.96 kg. How much heavier is the first parcel's contents in kilograms? :: 0.37 :: Contents: 7.205 - 0.875 = 6.330 kg. Difference: 6.330 - 5.960 = 0.370 kg.
After spending 12.85 dollars and 7.68 dollars, Jo has 9.47 dollars. How many dollars did Jo have initially? :: 30 :: Reverse the spending: 9.47 + 12.85 + 7.68 = 30.00.
A runner's target is 25 km. She runs 8.375 km Monday and 0.85 km less Tuesday. How many kilometres remain? :: 9.1 :: Tuesday: 7.525 km. Total: 15.900 km. Remaining: 25 - 15.9 = 9.1 km.
""")
add(5, 4, """
Find x: x + 5/6 - 3/8 = 1 1/4. Give a simplified fraction. :: 19/24 :: x = 30/24 - 20/24 + 9/24 = 19/24.
A rope is 8 1/6 m long. Pieces of 2 3/4 m and 1 5/8 m are cut off. How many metres remain? Give a mixed number. :: 3 19/24 :: In twenty-fourths: 196/24 - 66/24 - 39/24 = 91/24 = 3 19/24.
Three fractions total 2. Two are 7/9 and 5/12. Find the third in simplest form. :: 29/36 :: 2 - 7/9 - 5/12 = 72/36 - 28/36 - 15/36 = 29/36.
How much greater is 3/4 + 5/6 than 7/8 + 1/2? Give a simplified fraction. :: 5/24 :: The sums are 38/24 and 33/24, with difference 5/24.
A tank starts 7/8 full. First 1/3 of its full capacity is removed, then 1/4 of its full capacity is added. What fraction full is it? :: 19/24 :: 7/8 - 1/3 + 1/4 = 21/24 - 8/24 + 6/24 = 19/24.
""")
add(5, 5, """
A school orders 48 boxes of 125 pencils. It keeps 720 pencils and shares the rest equally among 24 classes. How many per class? :: 220 :: (48 × 125 - 720) ÷ 24 = 5280 ÷ 24 = 220.
There are 1573 passengers. Coaches seat 48 each. How many coaches are needed? :: 33 :: 32 coaches seat 1536, leaving 37 passengers who need another coach.
A number divided by 36 gives quotient 127 and remainder 19. Find the number. :: 4591 :: 36 × 127 + 19 = 4572 + 19 = 4591.
A factory makes 235 items daily for 28 days. It packs them in cartons of 24. How many full cartons are made? :: 274 :: 235 × 28 = 6580; 6580 ÷ 24 = 274 remainder 4.
Two orders cost the same. The first has 36 items at 48 dollars each. The second has 54 identical items. What is the price per item in the second order? :: 32 :: Total cost: 36 × 48 = 1728 dollars. 1728 ÷ 54 = 32 dollars.
""")
add(5, 6, """
A tank holds 24 L and is 3/4 full. Then 2/3 of the water present is used. How many litres remain? :: 6 :: Initially 18 L; one third remains, so 18 × 1/3 = 6 L.
A rectangle is 2 1/4 m long and 1 2/3 m wide. What is its area in square metres? Give a mixed number. :: 3 3/4 :: 9/4 × 5/3 = 45/12 = 15/4 = 3 3/4.
Mia reads 2/5 of a book Monday and 1/3 of the remaining pages Tuesday. What fraction of the whole book is unread? :: 2/5 :: After Monday, 3/5 remains. Two thirds of that remains Tuesday: 2/3 × 3/5 = 2/5.
A recipe uses 1 1/2 cups of flour per batch. You make 2 2/3 batches. How many cups are used? :: 4 :: 3/2 × 8/3 = 4 cups.
A garden covers 5/6 of a field. Vegetables cover 3/5 of the garden. What fraction of the field is garden but not vegetables? :: 1/3 :: The non-vegetable part is 2/5 of the garden: 2/5 × 5/6 = 1/3.
""")
add(5, 7, """
A 5 m ribbon loses 1 m. The remainder is cut into 1/3 m pieces. How many pieces are made? :: 12 :: (5 - 1) ÷ (1/3) = 4 × 3 = 12.
Three children share 1/2 of a cake equally. Each share is then split into 2 equal pieces. What fraction of the original cake is one final piece? :: 1/12 :: (1/2) ÷ 3 ÷ 2 = 1/12.
Four litres of juice fill cups holding 1/8 L each. Six cups are served. How many full cups of juice remain? :: 26 :: 4 ÷ (1/8) = 32 cups. 32 - 6 = 26.
Find x: x ÷ (1/5) = 35. :: 7 :: Dividing by 1/5 multiplies by 5. Thus 5x = 35 and x = 7.
One third of a kilogram of spice is shared equally among 4 jars. What fraction of a kilogram is in 3 jars? :: 1/4 :: Each jar has 1/12 kg. Three jars have 3/12 = 1/4 kg.
""")
add(5, 8, """
Six notebooks cost 2.75 dollars each and three pens cost 1.48 dollars each. What is the total cost in dollars? :: 20.94 :: 6 × 2.75 + 3 × 1.48 = 16.50 + 4.44 = 20.94.
A rectangle is 3.6 m by 2.75 m. A 1.2 m by 0.5 m corner is removed. What area remains in square metres? :: 9.3 :: 3.6 × 2.75 - 1.2 × 0.5 = 9.9 - 0.6 = 9.3.
A 0.85 kg package contains 0.07 kg of wrapping. What is the contents' total mass for 24 packages in kilograms? :: 18.72 :: Each contains 0.78 kg. 24 × 0.78 = 18.72 kg.
Given 247 × 36 = 8892, find 2.47 × 0.36. :: 0.8892 :: Each factor is divided by 100, so divide the product by 10000: 0.8892.
A cyclist travels 12.5 km each hour for 1.6 hours and then 8.4 km each hour for 0.5 hour. What is the total distance in kilometres? :: 24.2 :: 12.5 × 1.6 + 8.4 × 0.5 = 20 + 4.2 = 24.2.
""")
add(5, 9, """
A 9.6 m rope loses 0.6 m. The rest is cut into 0.75 m lengths. How many lengths are made? :: 12 :: (9.6 - 0.6) ÷ 0.75 = 9 ÷ 0.75 = 12.
Four identical bottles together hold 3.6 L. How many of these bottles are needed to hold 10.8 L? :: 12 :: Each holds 3.6 ÷ 4 = 0.9 L. 10.8 ÷ 0.9 = 12.
Find x: 0.24 × x = 1.8 + 0.6. :: 10 :: The right side is 2.4. x = 2.4 ÷ 0.24 = 10.
You have 20 dollars. Each pen costs 1.65 dollars. What is the greatest number of pens you can buy? :: 12 :: 12 pens cost 19.80 dollars; 13 cost 21.45, which exceeds 20.
A 2.4 kg bag of flour makes 8 equal batches. How many batches can 3.75 kg make if partial batches are allowed? :: 12.5 :: Each uses 0.3 kg. 3.75 ÷ 0.3 = 12.5 batches.
""")
add(5, 10, """
A number is multiplied by 1000 and then divided by 100, producing 47.2. What was the original number? :: 4.72 :: The combined operation multiplies by 10. 47.2 ÷ 10 = 4.72.
Find n: 0.0063 × 10^n = 63. :: 4 :: Multiplying by 10000 moves the decimal four places: n = 4.
Evaluate 7.25 × 10^3 + 4.8 × 10^2. :: 7730 :: 7250 + 480 = 7730.
How many times as large is 8 × 10^5 as 8 × 10^2? :: 1000 :: The equal factors of 8 cancel. 10^5 ÷ 10^2 = 10^3 = 1000.
One bead has mass 0.045 g. A box contains 10000 beads and has empty mass 0.08 kg. What is the total mass in kilograms? :: 0.53 :: Beads weigh 450 g = 0.45 kg. Add 0.08 kg to get 0.53 kg.
""")
add(5, 11, """
A rectangular tank is 12 cm by 8 cm by 10 cm. It is half full. How many cubic centimetres of water are needed to fill it? :: 480 :: Capacity is 12 × 8 × 10 = 960. Half the capacity is 480.
A prism has volume 360 cubic centimetres and base dimensions 9 cm by 5 cm. What is its height in centimetres? :: 8 :: Base area: 45. Height: 360 ÷ 45 = 8.
A solid is a 10 cm by 6 cm by 4 cm prism with a 3 cm by 2 cm by 4 cm section removed. What is its volume in cubic centimetres? :: 216 :: 10 × 6 × 4 - 3 × 2 × 4 = 240 - 24 = 216.
A cube of side 4 cm and a prism of base 8 cm by 2 cm have equal volumes. Find the prism's height in centimetres. :: 4 :: Cube volume: 64. Prism base area: 16. Height: 64 ÷ 16 = 4.
A tank has base 15 cm by 10 cm. Water rises from 4 cm to 7 cm when a solid is fully submerged without spilling. What is the solid's volume in cubic centimetres? :: 450 :: Displaced volume is base area × rise = 15 × 10 × 3 = 450.
""")
add(5, 12, """
Three corners of an axis-aligned rectangle are (2, 3), (8, 3) and (8, 7). What is its area in square units? :: 24 :: Width is 8 - 2 = 6; height is 7 - 3 = 4. Area: 24.
Start at (3, 2), move 5 units right, 6 up and 2 left. What is your final x-coordinate? :: 6 :: Only horizontal moves change x: 3 + 5 - 2 = 6.
A point has y-coordinate twice its x-coordinate. The coordinates sum to 12. What is its y-coordinate? :: 8 :: Three equal parts total 12, so x = 4 and y = 8.
A route goes from (1, 2) to (7, 2), then to (7, 6), then to (4, 6). What is the total route length in units? :: 13 :: Segment lengths are 6, 4 and 3. Total: 13.
An axis-aligned square has opposite corners (2, 1) and (7, 6). What is its perimeter in units? :: 20 :: Both coordinate differences are 5, giving side length 5 and perimeter 4 × 5 = 20.
""")
add(5, 13, """
Evaluate 96 ÷ (4 + 8) + 3 × (11 - 5). :: 26 :: 96 ÷ 12 + 3 × 6 = 8 + 18 = 26.
Pattern A starts at 2 and adds 3 each term. Pattern B starts at 5 and adds 6 each term. What is B minus A at the fifth term? :: 15 :: Fifth terms: A = 14 and B = 29. Difference: 15.
A machine multiplies its input by 4, then subtracts 7. Its output is 29. What was the input? :: 9 :: Reverse the rule: (29 + 7) ÷ 4 = 9.
Write parentheses around one pair of adjacent numbers in 8 + 4 × 3 - 2 to make the result 34. Which two numbers go inside? Answer in order, separated by a comma. :: 8, 4 :: (8 + 4) × 3 - 2 = 12 × 3 - 2 = 34.
A club buys 6 packs of 18 stickers, keeps 12 stickers and shares the rest among 8 children. How many stickers does each child receive? :: 12 :: (6 × 18 - 12) ÷ 8 = 96 ÷ 8 = 12.
""")
add(5, 14, """
A 2.4 km trail has 350 m closed at each end. How many metres remain open? :: 1700 :: 2.4 km = 2400 m. Subtract 700 m to get 1700 m.
Three containers each hold 1.25 L. Their contents fill 250 mL bottles. How many bottles are filled? :: 15 :: Total: 3.75 L = 3750 mL. 3750 ÷ 250 = 15.
A parcel weighs 4 lb 6 oz. Another weighs 2 lb 11 oz. What is their combined mass in ounces? Use 16 oz = 1 lb. :: 113 :: First: 70 oz. Second: 43 oz. Total: 113 oz.
A film lasts 1.75 hours. A 12-minute introduction is added. What is the total time in minutes? :: 117 :: 1.75 × 60 = 105 minutes. Add 12 to get 117.
A 3-yard ribbon loses 18 inches. How many 9-inch pieces can be cut from the remainder? Use 36 inches = 1 yard. :: 10 :: 3 × 36 - 18 = 90 inches. 90 ÷ 9 = 10 pieces.
""")
add(5, 15, """
A line plot has 2 marks at 1/4 m, 3 at 1/2 m and 1 at 3/4 m. Each mark represents a ribbon. What is their total length in metres? Give a mixed number. :: 2 3/4 :: 2 × 1/4 + 3 × 1/2 + 3/4 = 11/4 = 2 3/4.
A line plot has 2 marks at 1/2 kg, 3 at 3/4 kg and 2 at 1 kg. What is the median mass in kilograms? :: 3/4 :: There are 7 values. The fourth is in the 3/4 kg group.
Five ribbons have lengths 1/4, 1/2, 1/2, 3/4 and 1 m. How many metres longer are the longest two combined than the shortest two combined? :: 1 :: Longest total: 7/4. Shortest total: 3/4. Difference: 1 m.
A line plot has 3 marks at 1/4 L and 2 at 3/4 L. How much liquid in litres must be added to make 3 L altogether? :: 3/4 :: Current total: 3/4 + 6/4 = 9/4 L. Shortfall: 12/4 - 9/4 = 3/4 L.
Seven lengths in order are 1/4, 1/2, 1/2, 3/4, 1, 1, 1 1/4 m. Remove the two longest. What is the new median in metres? :: 1/2 :: Five lengths remain: 1/4, 1/2, 1/2, 3/4, 1. The third is 1/2 m.
""")
add(5, 16, """
A triangle has two equal angles and its third angle is 100°. What is each equal angle in degrees? :: 40 :: The two equal angles total 180 - 100 = 80°, so each is 40°.
A quadrilateral has four equal sides and one right angle. What is its most specific name? :: square :: Four equal sides make it a rhombus; a right angle forces all its angles to be right angles, making a square.
Which statement is always true? Choices: A) every rectangle is a square | B) every rhombus is a rectangle | C) every square is both a rectangle and a rhombus | D) every parallelogram is a rhombus Answer with the letter only. :: C :: Squares have four right angles and four equal sides, meeting both definitions.
A triangle has angles 35°, 55° and 90°. Classify it by both sides and angles. Choices: A) isosceles right | B) scalene right | C) scalene acute | D) equilateral Answer with the letter only. :: B :: The angles are all different, so the sides are all different; the 90° angle makes it right.
A non-square rhombus and a non-square rectangle share which property? Choices: A) four equal sides | B) four right angles | C) two pairs of parallel sides | D) exactly one pair of parallel sides Answer with the letter only. :: C :: Both are parallelograms, so both have two pairs of parallel sides.
""")
add(6, 1, """
Red to blue beads are in ratio 3:5. There are 64 beads. If 8 red beads are added, what is the new red-to-blue ratio in simplest form? :: 4:5 :: Initially red = 24 and blue = 40. The new ratio is 32:40 = 4:5.
A drink mixes juice and water in ratio 2:7. How many litres of juice are needed for 36 L of drink? :: 8 :: There are 9 parts, each 4 L. Juice occupies 2 parts, or 8 L.
Two numbers are in ratio 4:9 and differ by 35. What is their sum? :: 91 :: Five parts equal 35, so each part is 7. The sum is 13 × 7 = 91.
A class has boys to girls in ratio 5:6. There are 3 more girls than boys. How many students are in the class? :: 33 :: One ratio part equals 3 students. Eleven parts equal 33.
A recipe's flour-to-sugar ratio is 5:2. A baker has 15 cups flour and 8 cups sugar. How many cups of sugar remain after using all the flour? :: 2 :: Fifteen cups flour need 6 cups sugar. The remaining sugar is 8 - 6 = 2 cups.
""")
add(6, 2, """
A 5 1/4 m rope loses 3/4 m. The rest is cut into 3/8 m pieces. How many pieces result? :: 12 :: (21/4 - 3/4) ÷ (3/8) = 9/2 × 8/3 = 12.
Evaluate (2/3 + 5/6) ÷ (3/4 - 1/4). :: 3 :: The numerator is 3/2 and denominator 1/2. Their quotient is 3.
One batch needs 3/5 kg flour. How many full batches can be made from 4 1/4 kg? :: 7 :: (17/4) ÷ (3/5) = 85/12 = 7 1/12. Only 7 full batches are possible.
Find x: x ÷ (5/8) = 2 2/5. Give a mixed number. :: 1 1/2 :: x = 12/5 × 5/8 = 3/2 = 1 1/2.
A tank contains 7.5 L. After 1.35 L is removed, the remainder fills 0.15 L cups. How many cups are filled? :: 41 :: (7.5 - 1.35) ÷ 0.15 = 6.15 ÷ 0.15 = 41.
""")
add(6, 3, """
A jacket costs 72 dollars after a 20% discount. What was its original price in dollars? :: 90 :: The sale price is 80% of the original: 72 ÷ 0.8 = 90.
A runner covers 9 km in 45 minutes. At this constant rate, how far in kilometres will she run in 1 hour 20 minutes? :: 16 :: Rate: 9 ÷ 45 = 0.2 km/min. In 80 minutes: 16 km.
A class has 30 students, 40% of whom cycle to school. Five more cyclists join. What percent of the new class cycles? Round to the nearest tenth and omit %. :: 48.6 :: Originally 12 cycle; now 17 of 35 do. 17/35 × 100 = 48.571...%, rounding to 48.6%.
Store A sells 6 pens for 4.50 dollars. Store B sells 8 for 5.60 dollars. How many dollars are saved by buying 24 pens at the cheaper store? :: 1.2 :: A charges 0.75 per pen and B 0.70. Savings for 24: 24 × 0.05 = 1.20.
A tank is 35% full with 84 L. How many more litres make it 80% full? :: 108 :: Capacity: 84 ÷ 0.35 = 240 L. Additional 45%: 0.45 × 240 = 108 L.
""")
add(6, 4, """
Evaluate 3^3 + 48 ÷ (2^3 - 2). :: 35 :: 27 + 48 ÷ 6 = 27 + 8 = 35.
Evaluate (5^2 - 3^2)^2 ÷ 8. :: 32 :: (25 - 9)^2 ÷ 8 = 256 ÷ 8 = 32.
Find the positive whole number n: 2^n + 3^2 = 41. :: 5 :: 2^n = 32, so n = 5.
Evaluate (1/2)^2 + (3/4) ÷ (3/2). Give a simplified fraction. :: 3/4 :: 1/4 + 1/2 = 3/4.
Two expressions are A = 6 + 2 × 4^2 and B = (6 + 2 × 4)^2. Find B - A. :: 158 :: A = 38 and B = 14^2 = 196. Difference: 158.
""")
add(6, 5, """
A diver is at -18 m, rises 7 m, then descends 12 m. What is the final elevation in metres? :: -23 :: -18 + 7 - 12 = -23.
Two points are 17 units apart on a number line. One is -6 and the other is positive. Find the positive point. :: 11 :: Move 17 units right from -6: -6 + 17 = 11.
Find the negative number with absolute value 4 more than the absolute value of -9. :: -13 :: The required absolute value is 9 + 4 = 13. The negative number is -13.
An elevator travels from -3 to 8, then to -5. How many floor intervals does it travel in total? :: 24 :: First trip: 11 intervals. Second: 13. Total: 24.
A temperature is 6°C below zero. Another is 11°C warmer. What is the second temperature's distance from zero in degrees? :: 5 :: The second temperature is -6 + 11 = 5°C, which is 5 degrees from zero.
""")
add(6, 6, """
Simplify 4(3x + 2) - 2(x + 5), then evaluate at x = 3. :: 28 :: The expression is 12x + 8 - 2x - 10 = 10x - 2. At x = 3 it equals 28.
A trip costs 5 dollars plus 2 dollars per kilometre. Another trip costs 3 dollars plus 3 dollars per kilometre. For 6 km, how much more does the second cost? :: 4 :: First: 17 dollars. Second: 21 dollars. Difference: 4 dollars.
Find the greatest number of identical bags using all 48 red beads and 60 blue beads. How many beads are in each bag? :: 9 :: The GCF is 12 bags. Each has 4 red and 5 blue beads, or 9 total.
Three alarms ring every 8, 12 and 18 minutes. After ringing together, how many minutes until all three next ring together? :: 72 :: The LCM of 8, 12 and 18 is 2^3 × 3^2 = 72.
Evaluate 2a^2 - 3b + ab for a = 4 and b = 5. :: 37 :: 2 × 16 - 15 + 20 = 37.
""")
add(6, 7, """
Solve 3x + 7 = 46. :: 13 :: Subtract 7, then divide by 3: x = 39/3 = 13.
A club has 85 dollars and needs at least 160 dollars. Each ticket earns 6 dollars. What is the fewest whole tickets it must sell? :: 13 :: At least 75 more dollars are needed. 75 ÷ 6 = 12.5, so sell 13 tickets.
Solve x/4 + 2.5 = 7. :: 18 :: x/4 = 4.5, so x = 18.
A rectangle's length is 12 cm and perimeter is 38 cm. Write an equation using width w, then find w in centimetres. Enter only w. :: 7 :: 2(12 + w) = 38, so 12 + w = 19 and w = 7.
Find the greatest whole number n satisfying 4n + 3 < 28. :: 6 :: 4n < 25, so n < 6.25. The greatest whole number is 6.
""")
add(6, 8, """
A trapezoid has area 84 square centimetres, height 7 cm and one parallel side 10 cm. Find the other parallel side in centimetres. :: 14 :: (10 + b) × 7/2 = 84 gives 10 + b = 24 and b = 14.
A 12 cm by 9 cm rectangle has a triangle of base 8 cm and height 6 cm removed. What area remains in square centimetres? :: 84 :: Rectangle: 108. Triangle: 24. Difference: 84.
A triangle and parallelogram have equal areas and the same base of 10 cm. The triangle's height is 12 cm. What is the parallelogram's height in centimetres? :: 6 :: Triangle area: 10 × 12/2 = 60. Parallelogram height: 60/10 = 6.
A parallelogram has base 15 m and height 8 m. Its base is doubled and its height halved. What is the new area in square metres? :: 120 :: New dimensions: base 30 m, height 4 m. Area stays 120 square metres.
A composite region consists of a 7 m by 5 m rectangle and a non-overlapping triangle with base 7 m. The total area is 56 square metres. Find the triangle's height in metres. :: 6 :: Triangle area: 56 - 35 = 21. Height: 2 × 21/7 = 6.
""")
add(6, 9, """
A rectangle has opposite corners (-4, -2) and (5, 6), with sides parallel to the axes. Find its area. :: 72 :: Width: 9. Height: 8. Area: 72 square units.
Start at (-3, 5), reflect across the y-axis, then move 7 units left. What is the final x-coordinate? :: -4 :: Reflection gives x = 3; translating left gives 3 - 7 = -4.
A point lies on y = -3 and is 8 units from (2, -3). Its x-coordinate is negative. Find x. :: -6 :: Possible x-values are 2 ± 8, namely 10 and -6. Choose -6.
A rectangular fence has corners (-5, -1), (3, -1), (3, 4) and (-5, 4). Fencing costs 4 dollars per unit. What is the total cost in dollars? :: 104 :: Side lengths are 8 and 5. Perimeter: 26. Cost: 26 × 4 = 104.
A triangle has vertices (-2, 1), (6, 1) and (6, 7). Find its area in square units. :: 24 :: Its perpendicular base and height are 8 and 6. Area: 8 × 6/2 = 24.
""")
add(6, 10, """
A rectangular prism has volume 180 cubic centimetres, length 6 cm and width 5 cm. Find its total surface area in square centimetres. :: 192 :: Height: 180/(6 × 5) = 6. Surface area: 2(30 + 36 + 30) = 192.
An open-top box is 8 cm long, 5 cm wide and 3 cm high. What is its surface area excluding the top? :: 118 :: Base: 40. Four sides: 2 × 24 + 2 × 15 = 78. Total: 118 square centimetres.
A prism has a triangular base of base 6 cm and height 4 cm. Its volume is 108 cubic centimetres. What is the prism's length in centimetres? :: 9 :: Triangle area: 6 × 4/2 = 12. Prism length: 108/12 = 9.
A tank has base 12 cm by 10 cm. Submerging an object raises water by 2.5 cm without spilling. Find the object's volume in cubic centimetres. :: 300 :: Volume displaced: 12 × 10 × 2.5 = 300.
A prism has dimensions 1/2 m, 3/4 m and 2/3 m. How many such prisms have a total volume of 3 cubic metres? :: 12 :: One prism has volume 1/4 cubic metre. 3 ÷ (1/4) = 12.
""")
add(6, 11, """
Five numbers have mean 12. Four are 7, 9, 14 and 16. Find the fifth. :: 14 :: Total must be 60. Known total is 46, leaving 14.
The data are 2, 4, 6, 8 and 30. Remove 30. By how much does the mean decrease? :: 5 :: Original mean: 50/5 = 10. New mean: 20/4 = 5. Decrease: 5.
For 3, 5, 7, 9, 11 and 13, find the IQR using the median of each half. :: 6 :: Lower half median is 5; upper half median is 11. IQR = 6.
Four values have mean 10 and mean absolute deviation 2. If 5 is added to every value, what is the new mean absolute deviation? :: 2 :: The mean also increases by 5, so every distance from the mean remains unchanged.
Six scores have mean 14. Adding one more score raises the mean to 15. What score was added? :: 21 :: Original total: 84. New total: 105. Added score: 21.
""")
add(7, 1, """
A recipe uses 3/4 cup of sugar for 2 1/2 cups of flour. How many cups of sugar are needed for 10 cups of flour? :: 3 :: Ten is four times 2 1/2, so sugar is 4 × 3/4 = 3 cups.
At a constant rate, 8 machines make 240 parts per hour. How many parts do 5 such machines make in 3 hours? :: 450 :: Each machine makes 30 per hour. Five machines for 3 hours make 30 × 5 × 3 = 450.
y is proportional to x, and y = 18 when x = 12. Find x when y = 45. :: 30 :: The constant is 18/12 = 1.5. x = 45/1.5 = 30.
Two proportional plans cost 4.50 dollars for 3 GB and 8 dollars for 5 GB. How much less does the cheaper plan charge for 20 GB? :: 2 :: Rates are 1.50 and 1.60 per GB. Difference for 20 GB is 20 × 0.10 = 2 dollars.
A tap fills 2/3 of a tank in 8 minutes at a constant rate. How many minutes are needed for 5/6 of a tank? :: 10 :: A full tank takes 8 ÷ (2/3) = 12 minutes. Five sixths takes 10 minutes.
""")
add(7, 2, """
A price increases by 20% and then decreases by 20%. What percent of the original price remains? Enter only the number. :: 96 :: Multiply by 1.2 × 0.8 = 0.96, or 96%.
A coat costs 81 dollars after a 25% discount and then an 8% tax on the sale price. What was the original price? :: 100 :: Original × 0.75 × 1.08 = 81. Since the product factor is 0.81, original = 100.
A runner covers 7/8 km in 5/12 hour. At that rate, how far in kilometres in 1 1/2 hours? Give a mixed number. :: 3 3/20 :: Rate: (7/8)/(5/12) = 21/10. Distance: 21/10 × 3/2 = 63/20 = 3 3/20.
A population rises from 240 to 300, then to 330. What is the overall percentage increase from 240? Enter only the number. :: 37.5 :: Increase: 90. Percentage: 90/240 × 100 = 37.5.
A 60-dollar item is discounted 15%, then a 5-dollar coupon is applied. What is the effective percentage discount? Round to the nearest tenth and omit %. :: 23.3 :: Final price: 60 × 0.85 - 5 = 46. Discount: 14/60 × 100 = 23.333...%, rounding to 23.3%.
""")
add(7, 3, """
Evaluate -18 - (-7) + 12 - 25. :: -24 :: -18 + 7 + 12 - 25 = -24.
Find x: -14 - x = 9 - (-6). :: -29 :: The right side is 15. -14 - x = 15 gives -x = 29 and x = -29.
A submarine starts at -45 m, rises 18 m, descends 32 m and rises 11 m. What is its final elevation? :: -48 :: -45 + 18 - 32 + 11 = -48 m.
A bank balance is -28 dollars. After a deposit and a 47-dollar purchase, it is 16 dollars. What was the deposit? :: 91 :: -28 + d - 47 = 16 gives d = 91.
Find the distance between the values of -8 - 13 and 6 - (-9) on a number line. :: 36 :: The values are -21 and 15. Distance: 15 - (-21) = 36.
""")
add(7, 4, """
Evaluate -2 3/4 + 1 5/6 - (-7/12). Give a simplified fraction. :: -1/3 :: In twelfths: -33/12 + 22/12 + 7/12 = -4/12 = -1/3.
Find x: x - (-3.75) = -1.2 - 4.85. :: -9.8 :: x + 3.75 = -6.05, so x = -9.80.
A temperature starts at -4.5°C, rises 7.25°C and falls 5.8°C. What is the final temperature? :: -3.05 :: -4.5 + 7.25 - 5.8 = -3.05°C.
Two points are at -3 1/3 and 2 5/6. Find their distance as a mixed number. :: 6 1/6 :: 2 5/6 - (-3 1/3) = 17/6 + 20/6 = 37/6 = 6 1/6.
A balance changes by -12.85, +7.60 and -4.95 dollars, ending at -3.20 dollars. What was the starting balance? :: 7 :: Net change: -10.20. Starting balance: -3.20 - (-10.20) = 7.00.
""")
add(7, 5, """
Evaluate (-3)^3 ÷ 9 - (-4)(-2). :: -11 :: -27/9 - 8 = -3 - 8 = -11.
Find x: (-5/6)x = 2 1/2. :: -3 :: x = (5/2) ÷ (-5/6) = -3.
The product of four negative integers is 120. Three are -2, -3 and -4. Find the fourth. :: -5 :: The known product is -24. 120 ÷ (-24) = -5.
A temperature falls 1.5°C per hour for 6 hours from 4°C. What is the final temperature? :: -5 :: Change is -1.5 × 6 = -9°C. Final temperature is 4 - 9 = -5°C.
Evaluate [(-8)(3) - (-18)] ÷ (-2). :: 3 :: The numerator is -24 + 18 = -6. Dividing by -2 gives 3.
""")
add(7, 6, """
Solve 4(2x - 3) - 5 = 3x + 18. :: 7 :: 8x - 17 = 3x + 18, so 5x = 35 and x = 7.
A taxi charges 4.50 dollars plus 1.75 dollars per kilometre. With 22 dollars, what is the maximum whole number of kilometres affordable? :: 10 :: 4.50 + 1.75k ≤ 22 gives k ≤ 10.
Find the least integer x satisfying -3x + 8 < -10. :: 7 :: -3x < -18. Dividing by -3 reverses the sign: x > 6. Least integer: 7.
Two consecutive odd integers have sum 56. What is the larger? :: 29 :: x + (x + 2) = 56 gives x = 27. The larger is 29.
A rectangle has length 3w - 2 and width w. Its perimeter is 44. Find its area. :: 96 :: 2(4w - 2) = 44 gives w = 6 and length 16. Area: 96.
""")
add(7, 7, """
A bag has 3 red and 2 blue counters. Draw two without replacement. Find the probability both are red. :: 3/10 :: (3/5)(2/4) = 6/20 = 3/10.
Two fair dice are rolled. Find the probability that their sum is 9. :: 1/9 :: Four of 36 equally likely outcomes work: (3,6), (4,5), (5,4), (6,3). Thus 4/36 = 1/9.
A random sample of 80 students includes 28 cyclists. Use that proportion to predict the number of cyclists among 600 students. :: 210 :: 28/80 × 600 = 210.
The data are 4, 6, 8, 10 and 12. One value of 30 is added. How much does the mean increase? Give a simplified fraction. :: 11/3 :: Original mean: 8. New mean: 70/6 = 35/3. Increase: 35/3 - 8 = 11/3.
A fair coin is flipped three times. Find the probability of at least one tail. :: 7/8 :: The only excluded outcome is HHH, probability 1/8. Thus 1 - 1/8 = 7/8.
""")
add(7, 8, """
A map uses 1 cm for 2.5 km. A route measures 7.2 cm. At 6 km/h, how long is the actual route in hours? :: 3 :: Actual distance: 7.2 × 2.5 = 18 km. Time: 18/6 = 3 hours.
A rectangle is 6 cm by 4 cm. Its scaled copy has area 54 square centimetres. What is the copy's perimeter in centimetres? :: 30 :: The area factor is 54/24 = 2.25, so the length factor is 1.5. The copy is 9 cm by 6 cm, with perimeter 30 cm.
A shape is enlarged by factor 3 and then reduced by factor 0.4. An original side is 15 cm. What is its final length? :: 18 :: Combined factor: 3 × 0.4 = 1.2. Length: 15 × 1.2 = 18 cm.
Two drawings represent the same wall. One uses 1 cm for 4 m and shows 6 cm. The other uses 1 cm for 3 m. How long is the wall in the second drawing? :: 8 :: Real length: 6 × 4 = 24 m. Second drawing length: 24/3 = 8 cm.
A model rectangle is 8 cm by 5 cm at scale 1:200. What is the real area in square metres? :: 160 :: Real dimensions are 16 m and 10 m. Area: 160 square metres.
""")
add(7, 9, """
Two supplementary angles have measures (3x + 10)° and (5x - 6)°. Find the larger angle in degrees. :: 104 :: 8x + 4 = 180 gives x = 22. The angles are 76° and 104°.
A circular ring has outer diameter 20 cm and inner diameter 12 cm. Its area is kπ square centimetres. Find k. :: 64 :: Radii are 10 and 6. Area: π(100 - 36) = 64π.
A circle's radius doubles. Its original area is 18π square units. What is the coefficient of π in the increase in area? :: 54 :: The area quadruples to 72π. Increase: 72π - 18π = 54π.
A triangle has angles x°, (2x + 10)° and (3x - 10)°. Find its largest angle. :: 80 :: 6x = 180 gives x = 30. Angles: 30°, 70°, 80°.
A semicircle has radius 7 cm. Find its perimeter including its diameter, using π = 22/7. :: 36 :: Curved edge: πr = 22 cm. Diameter: 14 cm. Total: 36 cm.
""")
add(8, 1, """
Evaluate (3 × 10^5)(8 × 10^-3). Give an ordinary decimal number. :: 2400 :: 24 × 10^2 = 2400.
For nonzero x, simplify (x^3)^4 ÷ (x^5 × x^-2). Enter the final exponent of x. :: 9 :: The numerator is x^12; the denominator is x^3. Quotient: x^9.
Find the smallest whole number n such that n^2 > 150. :: 13 :: 12^2 = 144 and 13^2 = 169, so 13 is the smallest.
A file is 4.8 × 10^8 bytes. A connection sends 1.2 × 10^6 bytes per second while active, but is active for only 80% of the elapsed time. How many elapsed seconds are needed? :: 500 :: Active transfer time is (4.8/1.2) × 10^2 = 400 seconds. Since that is 80% of elapsed time, divide by 0.8 to obtain 500 seconds.
Evaluate sqrt(144) - cube_root(-125) + 2^-2. Give a decimal. :: 17.25 :: 12 - (-5) + 1/4 = 17.25.
""")
add(8, 2, """
Solve 3(2x - 5) - 2(x + 4) = 5x - 17. :: -6 :: 4x - 23 = 5x - 17, giving x = -6.
Solve (x - 2)/3 + (x + 1)/4 = 5. :: 65/7 :: Multiply by 12: 4x - 8 + 3x + 3 = 60. Thus 7x = 65.
For what value of k does 4(x + 3) = 4x + k have infinitely many solutions? :: 12 :: The left side expands to 4x + 12. Equality for every x requires k = 12.
A number is doubled and 7 is added. The result is 5 less than three times the original number. Find it. :: 12 :: 2x + 7 = 3x - 5, so x = 12.
Solve 0.4(5x - 3) = 1.5x + 2.8. :: 8 :: 2x - 1.2 = 1.5x + 2.8 gives 0.5x = 4, so x = 8.
""")
add(8, 3, """
A line passes through (-2, 7) and (4, -5). What is its y-intercept? :: 3 :: Slope: (-5 - 7)/(4 + 2) = -2. Using 7 = -2(-2) + b gives b = 3.
Plan A costs 25 + 8m dollars and Plan B costs 55 + 5m dollars. At how many months m are the costs equal? :: 10 :: 25 + 8m = 55 + 5m gives 3m = 30, so m = 10.
A tank has 140 L after 3 minutes and 100 L after 7 minutes. It drains linearly. At what elapsed time in minutes is it empty? :: 17 :: Rate is -10 L/min. Initial amount is 170 L, so empty at 17 minutes.
For f(x) = -3x + 8, find x such that f(x) = f(2) + 9. :: -1 :: f(2) = 2, so target output is 11. -3x + 8 = 11 gives x = -1.
A linear function has f(1) = 4 and f(5) = 16. Find f(10). :: 31 :: Slope: 12/4 = 3. The function is f(x) = 3x + 1, so f(10) = 31.
""")
add(8, 4, """
Solve 3x + 2y = 19 and 5x - y = 23. Enter x, y in that order. :: 5, 2 :: Doubling the second equation and adding gives 13x = 65. Then x = 5 and y = 2.
There are 30 tickets, adult tickets at 12 dollars and child tickets at 7 dollars. Total sales are 265 dollars. How many adult tickets were sold? :: 11 :: Let a be adults. 12a + 7(30 - a) = 265 gives 5a = 55 and a = 11.
For which k does 2x + 3y = 7 and 4x + ky = 14 have infinitely many solutions? :: 6 :: The second equation must be twice the first, so k = 6.
A mother is three times her child's age. In 12 years she will be twice the child's age. How old is the child now? :: 12 :: 3c + 12 = 2(c + 12) gives c = 12.
Two numbers sum to 41. Twice the larger minus three times the smaller is 17. Find the smaller. :: 13 :: Let smaller be s. 2(41 - s) - 3s = 17 gives 82 - 5s = 17, so s = 13.
""")
add(8, 5, """
A 13 m ladder touches a wall 12 m high. Its foot is moved 4 m farther from the wall. What new height does it reach? Give an exact answer using sqrt. :: sqrt(88)|2sqrt(22) :: Original distance is sqrt(169 - 144) = 5 m. New distance is 9 m. Height: sqrt(169 - 81) = sqrt(88).
A cone has volume 96π cubic centimetres and radius 4 cm. Find its height. :: 18 :: (1/3)π × 16 × h = 96π gives h = 18 cm.
A cylinder and cone have the same radius and height. Their combined volume is 144π. What is the cylinder's volume coefficient of π? :: 108 :: The cone is one third the cylinder, so total is 4/3 of cylinder. Cylinder volume: 144π × 3/4 = 108π.
A rectangle's diagonal is 17 cm and one side is 8 cm. Find its area. :: 120 :: The other side is sqrt(289 - 64) = 15 cm. Area: 8 × 15 = 120 square centimetres.
Two same-side interior angles between parallel lines are (4x + 10)° and (6x - 20)°. Find the smaller angle. :: 86 :: They total 180°, so 10x - 10 = 180 and x = 19. Angles: 86° and 94°.
""")
add(8, 6, """
Reflect (3, -4) across the y-axis, then rotate it 90° counterclockwise about the origin. Enter the final x, y coordinates. :: 4, -3 :: Reflection gives (-3, -4). The rotation rule (-y, x) gives (4, -3).
Dilate (-2, 5) by factor 3 about the origin, then translate by (4, -7). Enter the final x, y coordinates. :: -2, 8 :: Dilation gives (-6, 15); translation gives (-2, 8).
Reflect (7, -2) across x = 3. What is the new x-coordinate? :: -1 :: The point is 4 units right of x = 3. Its image is 4 units left, at x = -1.
A triangle has area 18 square units. A dilation changes its side length from 6 to 10 units. What is the image area? :: 50 :: Scale factor: 10/6 = 5/3. Area: 18 × 25/9 = 50.
A translation moves (-4, 6) to (3, 1). Where does it move (2, -5)? Enter x, y. :: 9, -10 :: Translation vector is (7, -5). Add it to (2, -5) to get (9, -10).
""")
add(8, 7, """
A model predicts y = 2.5x + 4. At x = 6, the observed y is 22. Find the residual, defined as observed minus predicted. :: 3 :: Predicted y is 19. Residual: 22 - 19 = 3.
A trend line passes through (2, 7) and (8, 19). What does it predict at x = 11? :: 25 :: Slope is 12/6 = 2 and intercept 3. At 11, y = 25.
In a survey, 18 of 30 cyclists wear helmets and 8 of 20 scooter riders wear helmets. What percent of all respondents wear helmets? Enter only the number. :: 52 :: Total helmet wearers: 26 of 50. Percentage: 52%.
A model trained on ages 8 to 16 predicts height. Predicting height at age 40 is what kind of use? Choices: A) interpolation | B) extrapolation | C) random sampling | D) a controlled experiment Answer with the letter only. :: B :: Age 40 lies outside the observed age range, so this is extrapolation.
A table gives x = 1, 2, 3, 4 and y = 3, 6, 12, 24. Does a single linear rule fit all four points? Answer yes or no. :: no :: Consecutive y-differences are 3, 6 and 12, not a constant rate of change.
""")
add(9, 1, """
Simplify 3(2x - 5) - 2(4x + 1), then evaluate at x = -3. :: -11 :: The expression is -2x - 17. At x = -3 it is 6 - 17 = -11.
Evaluate (a^2 - 2ab + b^2)/(a - b) for a = -2 and b = 3. :: -5 :: The numerator is (a - b)^2 = 25 and the denominator is -5. Quotient: -5.
For which real x is (x + 4)/(2x - 6) undefined? :: 3 :: The denominator is zero when 2x - 6 = 0, so x = 3.
The expression 5x - 2(x - k) equals 3x + 14 for every x. Find k. :: 7 :: Expanding gives 3x + 2k. Thus 2k = 14 and k = 7.
Evaluate 2p^2 - (3q - p)/2 when p = -3 and q = 5. :: 9 :: 2 × 9 - (15 + 3)/2 = 18 - 9 = 9.
""")
add(9, 2, """
Solve (2x - 3)/4 - (x + 1)/6 = 5/3. :: 31/4 :: Multiply by 12: 6x - 9 - 2x - 2 = 20. Thus 4x = 31.
How many integers satisfy -7 < 3 - 2x ≤ 9? :: 8 :: Subtract 3 and divide by -2: -3 ≤ x < 5. Integers -3 through 4 total 8.
Find k so that 3(kx - 2) = 12x - 6 has infinitely many solutions. :: 4 :: Matching x-coefficients gives 3k = 12, so k = 4. The constants already match.
A rental costs 28 dollars plus 6 dollars per hour. A coupon subtracts 10 dollars. With 75 dollars, what is the greatest whole number of hours affordable? :: 9 :: 28 + 6h - 10 ≤ 75 gives h ≤ 9.5. Maximum whole hours: 9.
Solve 5 - 2(3x + 1) = 4(x - 2) + 7. :: 2/5 :: The equation becomes 3 - 6x = 4x - 1, so 10x = 4 and x = 2/5.
""")
add(9, 3, """
A car uses 7.5 L per 100 km. Fuel costs 1.60 dollars per litre. What is the fuel cost for 360 km in dollars? :: 43.2 :: Fuel: 360 × 7.5/100 = 27 L. Cost: 27 × 1.60 = 43.20.
A rectangular tank is 80 cm by 50 cm by 40 cm. It is 75% full. How many litres are present? Use 1000 cubic centimetres = 1 L. :: 120 :: Capacity: 160000 cubic centimetres = 160 L. Three quarters is 120 L.
A belt moves at 1.8 m/s for 12 minutes. How far does it move in kilometres? :: 1.296 :: Time: 720 seconds. Distance: 1.8 × 720 = 1296 m = 1.296 km.
A metal sample has mass 540 g and density 2.7 g per cubic centimetre. Its shape is a prism of base area 25 square centimetres. Find its height in centimetres. :: 8 :: Volume: 540/2.7 = 200 cubic centimetres. Height: 200/25 = 8.
A model uses scale 1:250. Its rectangular floor is 12 cm by 8 cm. Find the actual floor area in square metres. :: 600 :: Actual lengths: 30 m and 20 m. Area: 600 square metres.
""")
add(9, 4, """
A line passes through (-3, 8) and (5, -4). Find its x-intercept coordinate. :: 7/3 :: Slope is -12/8 = -3/2. Intercept b = 7/2. Set y = 0 to obtain x = 7/3.
A line with slope -2 passes through (k, 7) and (3, -1). Find k. :: -1 :: (-1 - 7)/(3 - k) = -2 gives 3 - k = 4, so k = -1.
A tank contains 230 L at minute 4 and 170 L at minute 10. It drains at a constant rate. How much was in it at minute 0? :: 270 :: The rate is -60/6 = -10 L/min. Add back 40 L to 230 to get 270 L.
The line 3x + 2y = 18 meets the axes. Find the area of the triangle formed with the axes. :: 27 :: Intercepts are 6 and 9. Triangle area: 6 × 9/2 = 27.
A line passes through (2, -3) and is parallel to y = 4x + 9. What is its y-coordinate at x = -1? :: -15 :: Its equation is y = 4x - 11. At x = -1, y = -15.
""")
add(9, 5, """
A line through (4, -3) is perpendicular to 2x - 3y = 9. Find its y-intercept. :: 3 :: The given slope is 2/3, so the new slope is -3/2. -3 = -6 + b gives b = 3.
Convert the line through (2, 5) and (6, 3) to Ax + By = C with relatively prime integer coefficients and A positive. Enter A, B, C. :: 1, 2, 12 :: Slope is -1/2, so y = -x/2 + 6 and x + 2y = 12.
The equation y - 7 = m(x + 2) passes through (4, -5). Find m. :: -2 :: Substitute: -5 - 7 = m(4 + 2), so -12 = 6m and m = -2.
A line has x-intercept 8 and y-intercept -6. Find y when x = 12. :: 3 :: Slope is 6/8 = 3/4. y = (3/4)(12) - 6 = 3.
Find k so that kx + 6y = 18 is parallel to y = -(2/3)x + 4. :: 4 :: The first slope is -k/6. Set -k/6 = -2/3 to obtain k = 4.
""")
add(9, 6, """
Solve 4x - 3y = 19 and 5x + 2y = 18. Enter x, y. :: 4, -1 :: Multiply the first by 2 and second by 3, then add: 23x = 92. Thus x = 4 and y = -1.
A cyclist rides 2.5 hours at either 12 or 18 km/h, covering 39 km. How many hours were spent at 18 km/h? :: 1.5 :: If t hours are fast, 18t + 12(2.5 - t) = 39. Thus 6t = 9 and t = 1.5.
A 20 L mixture is 35% juice. It is made from 20% and 50% juice mixtures. How many litres of the 50% mixture are used? :: 10 :: 0.5x + 0.2(20 - x) = 7 gives 0.3x = 3 and x = 10.
For what k do 3x - 2y = 5 and 6x - 4y = k have no solution? Choices: A) 10 | B) 5 | C) only 0 | D) no value Answer with the letter only. :: B :: The second left side doubles the first, so consistency requires k = 10. The listed value 5 makes the system inconsistent.
Two notebooks and three pens cost 13 dollars. Four notebooks and one pen cost 17 dollars. What is the cost of three notebooks and two pens? :: 15 :: Solving gives notebook = 3.80 and pen = 1.80. Then 3 × 3.80 + 2 × 1.80 = 15.
""")
add(9, 7, """
For x = 3, how many integer y-values satisfy y > 2x - 1 and y ≤ -x + 12? :: 4 :: The bounds are 5 < y ≤ 9. Values 6, 7, 8, 9 give 4.
A shop buys x notebooks at 4 dollars and y pens at 2 dollars, with budget 50 dollars and at least 18 items. If x = 6, what is the greatest feasible y? :: 13 :: Budget gives y ≤ 13; item count gives y ≥ 12. The greatest is 13.
Find the greatest integer y for which (4, y) satisfies 3x + 2y < 25 and y ≥ x - 2. :: 6 :: At x = 4, y < 6.5 and y ≥ 2. Greatest integer: 6.
For nonnegative x and y with x + y ≤ 10 and 2x + y ≤ 14, what is the greatest possible value of x + y? :: 10 :: The first constraint caps the sum at 10. The point (4, 6) satisfies both and attains 10.
How many nonnegative integer pairs (x, y) satisfy x + y ≤ 3? :: 10 :: For x = 0, 1, 2, 3 there are 4, 3, 2, 1 choices of y. Total: 10.
""")
add(9, 8, """
For f(x) = x^2 - 3x, find [f(5) - f(1)]/(5 - 1). :: 3 :: f(5) = 10 and f(1) = -2. The average rate is 12/4 = 3.
For f(x) = (x + 1)/(x - 4), which real input is excluded from its domain? :: 4 :: The denominator vanishes at x = 4, which must be excluded.
Let f(x) = 2x - 5 and g(x) = x^2. Find g(f(-2)). :: 81 :: f(-2) = -9; g(-9) = 81.
A one-to-one function f has f(3) = 11 and f(7) = 19. Find f^-1(19) - f^-1(11). :: 4 :: The inverse sends 19 to 7 and 11 to 3. Difference: 4.
For f(x) = x^2 on -2 ≤ x ≤ 3, what is the greatest value in its range? :: 9 :: The farthest permitted input from zero is 3. Its square is 9.
""")
add(9, 9, """
A fitted line is y = -1.5x + 20. At x = 8 the observed y is 11. Find the residual, observed minus predicted. :: 3 :: Predicted y is 8. Residual: 11 - 8 = 3.
A trend line through (2, 15) and (8, 39) predicts what y at x = 10? :: 47 :: Slope: 24/6 = 4. Intercept: 7. Prediction: 4 × 10 + 7 = 47.
For observations (1, 4), (2, 5), (3, 8), a proposed line is y = 2x + 1. Find the sum of squared residuals. :: 2 :: Predictions are 3, 5, 7, giving residuals 1, 0, 1 and squared sum 2.
Ice-cream sales and sunburn cases rise together. Which is the best conclusion? Choices: A) ice cream causes sunburn | B) sunburn causes ice-cream sales | C) warm sunny weather could influence both | D) the association proves causation Answer with the letter only. :: C :: A third variable can influence both quantities. Association alone cannot establish causation.
A line fitted to data with 5 ≤ x ≤ 20 is y = 3x + 5. Predictions are made at x = 12 and x = 25. Which predicted y-value comes from extrapolation? :: 80 :: Only x = 25 is outside the observed range. Its prediction is 3 × 25 + 5 = 80.
""")
add(9, 10, """
For 2, 4, 5, 7, 9, 11, 13, 30, find the upper outlier fence Q3 + 1.5 IQR using medians of halves. :: 23.25 :: Q1 = 4.5 and Q3 = 12. IQR = 7.5; upper fence = 12 + 11.25 = 23.25.
Eight values have mean 15. One value, 36, is removed. What is the new mean? :: 12 :: Original sum: 120. Remaining sum: 84 across 7 values, giving 12.
A class of 20 has mean score 72; another class of 30 has mean 82. Find the combined mean. :: 78 :: Weighted mean: (20 × 72 + 30 × 82)/50 = 3900/50 = 78.
Each value in a data set is multiplied by 3, then 5 is added. The old IQR is 8. What is the new IQR? :: 24 :: Multiplication triples the quartile difference; adding 5 cancels in the difference. New IQR: 24.
The sorted data are 3, 5, x, 10, 14. Their mean is 8. Find their median. :: 8 :: Total is 40; known values total 32, so x = 8. It is the middle value.
""")
add(9, 11, """
A table has 18 sport-and-music students, 12 sport-only, 22 music-only and 48 neither. Given a student takes music, find the probability they play a sport. :: 9/20 :: Among 40 music students, 18 play sport. 18/40 = 9/20.
The counts are 18 both, 12 sport-only, 22 music-only and 48 neither. Find the probability a random student participates in exactly one activity. :: 17/50 :: Exactly one includes 12 + 22 = 34 of 100. Probability: 17/50.
The counts are 18 both, 12 sport-only, 22 music-only and 48 neither. Are sport and music independent? Answer yes or no. :: no :: P(sport) = 0.30 and P(music) = 0.40, whose product is 0.12. P(both) = 0.18 differs.
Among 80 students, 50 study French, 36 study art and 22 study both. How many study neither? :: 16 :: At least one: 50 + 36 - 22 = 64. Neither: 80 - 64 = 16.
Of 40 bus riders, 30 arrive on time. Of 60 walkers, 54 arrive on time. Given an on-time student, what is the probability they walked? :: 9/14 :: There are 84 on-time students, 54 of whom walked. 54/84 = 9/14.
""")
add(9, 12, """
An arithmetic sequence has a_4 = 17 and a_10 = 41. Find a_20. :: 81 :: Six steps add 24, so d = 4. From a_10 to a_20 add 40, giving 81.
A geometric sequence has first term 3 and common ratio -2. Find the sixth term. :: -96 :: a_6 = 3(-2)^5 = -96.
An arithmetic sequence starts at 7 and adds 5. Which term is 102? :: 20 :: 7 + 5(n - 1) = 102 gives n - 1 = 19 and n = 20.
A positive geometric sequence has second term 12 and fourth term 108. Find its first term. :: 4 :: r^2 = 108/12 = 9 and r > 0, so r = 3. First term: 12/3 = 4.
Sequence A has a_n = 4n + 3. Sequence B has b_n = 7n - 12. At which positive integer n are they equal? :: 5 :: 4n + 3 = 7n - 12 gives 3n = 15, so n = 5.
""")
add(9, 13, """
Simplify (2x^3y^-2)^2/(4xy^-1) for nonzero x and y. Choices: A) x^5/y^3 | B) x^6/y^4 | C) x^5/y^5 | D) 4x^5/y^3 Answer with the letter only. :: A :: The numerator is 4x^6y^-4. Dividing gives x^5y^-3 = x^5/y^3.
Simplify 3sqrt(12) + 2sqrt(27) - sqrt(75). Write as a*sqrt(b). :: 7*sqrt(3)|7sqrt(3) :: The terms are 6sqrt(3), 6sqrt(3) and 5sqrt(3). Their combination is 7sqrt(3).
Evaluate (16^(3/4) × 8^(2/3))/2^3. :: 4 :: 16^(3/4) = 8 and 8^(2/3) = 4. Thus 32/8 = 4.
For positive x, sqrt(8x) = 12. Find x. :: 18 :: Squaring gives 8x = 144, so x = 18.
Simplify sqrt(50) × sqrt(18) - sqrt(144). :: 18 :: The product is sqrt(900) = 30. Subtract 12 to get 18.
""")
add(9, 14, """
A population begins at 500 and grows 20% each year. How many are present after three years? :: 864 :: 500(1.2)^3 = 864.
A machine's value is 12800 dollars after two yearly decreases of 20%. What was its original value? :: 20000 :: Original × 0.8^2 = 12800. Divide by 0.64 to get 20000.
For y = ab^x with a > 0 and b > 0, the points (1, 12) and (3, 48) lie on the graph. Find a. :: 6 :: b^2 = 48/12 = 4, so b = 2. Then a = 12/2 = 6.
A substance halves every 4 hours. Starting from 240 g, how many grams remain after 12 hours? :: 30 :: Three half-lives pass. 240 × (1/2)^3 = 30 g.
Plan A has value 100 × 2^n and Plan B has value 100 + 150n, for whole n ≥ 0. What is the first n for which A exceeds B? :: 3 :: At n = 0 values tie; at 1 A is smaller; at 2 they tie at 400. At 3, 800 > 550.
""")
add(9, 15, """
Rotate (4, -1) 90° clockwise about the origin, then translate by (-2, 5). Enter x, y. :: -3, 1 :: Clockwise rotation gives (-1, -4); translation gives (-3, 1).
Reflect (-3, 7) across y = x, then across the x-axis. Enter x, y. :: 7, 3 :: First swap coordinates to get (7, -3); then negate y to get (7, 3).
Dilate (5, 2) about centre (1, -2) with factor 3/2. Enter x, y. :: 7, 4 :: The displacement from centre is (4, 4). Scale it to (6, 6) and add the centre to get (7, 4).
A translation followed by reflection in the y-axis maps (2, 3) to (-7, 1). Find the translation vector. Enter its x and y components. :: 5, -2 :: Before reflection the point must be (7, 1). The translation is (7 - 2, 1 - 3) = (5, -2).
A triangle's area is 32. It is dilated by 3/4 then reflected. Find the final area. :: 18 :: Dilation multiplies area by 9/16; reflection preserves it. 32 × 9/16 = 18.
""")
add(9, 16, """
Reflect a point across x = 1, then across x = 4. What is the x-component of the equivalent translation? :: 6 :: The lines are 3 units apart. Two reflections translate by twice that distance: 6 units right.
Reflect first across the x-axis and then across a line through the origin at 35° counterclockwise from it. What is the equivalent counterclockwise rotation angle? :: 70 :: Two intersecting-line reflections rotate by twice the directed angle between the lines: 70°.
A figure is dilated by 2 then by 1/2 about the same centre. What is the combined scale factor? :: 1 :: The factors multiply: 2 × 1/2 = 1, so every point returns to its starting position.
Which property distinguishes a reflection from a translation? Choices: A) preserves length | B) preserves angles | C) reverses orientation | D) preserves parallel lines Answer with the letter only. :: C :: Both preserve lengths, angles and parallelism; a reflection reverses orientation, while a translation preserves it.
A regular hexagon is rotated about its centre. What is the third smallest positive rotation angle less than 360° that maps it onto itself? :: 180 :: The positive symmetries are 60°, 120°, 180°, 240°, 300°. The third is 180°.
""")
add(9, 17, """
Triangles ABC and DEF are congruent in that order. AB = 3x + 2 and DE = 5x - 8. Find AB. :: 17 :: Corresponding sides are equal: 3x + 2 = 5x - 8 gives x = 5. Then AB = 17.
In a parallelogram, adjacent angles are (4x + 10)° and (2x + 20)°. Find the larger angle. :: 110 :: Adjacent angles sum to 180, so 6x + 30 = 180 and x = 25. The angles are 110° and 70°.
Triangles ABC and ADC have AB = AD, BC = DC and common side AC. Which congruence criterion proves them congruent? :: SSS :: All three corresponding side pairs are equal, including AC by the reflexive property.
Two right triangles have equal hypotenuses. One has a leg of 8 and the other a corresponding leg of 8. Which criterion proves congruence? :: HL :: The hypotenuse and a corresponding leg are equal in right triangles, meeting HL.
An isosceles triangle has vertex angle (2x + 20)° and each base angle (3x - 10)°. Find the vertex angle. :: 65 :: 2x + 20 + 2(3x - 10) = 180 gives 8x = 180 and x = 22.5. Vertex angle: 65°.
""")
add(9, 18, """
A(-4, 2) and B(8, -6) are endpoints of a segment. P divides it internally with AP:PB = 1:3. Enter P's coordinates x, y. :: -1, 0 :: Move one quarter of B - A = (12, -8) from A: (-4, 2) + (3, -2) = (-1, 0).
A segment has midpoint (3, -2) and endpoint (-1, 5). Find the other endpoint. Enter x, y. :: 7, -9 :: Double the midpoint and subtract the known endpoint: (6, -4) - (-1, 5) = (7, -9).
Find the area of the triangle with vertices (-2, 1), (6, 1) and (2, 7). :: 24 :: The horizontal base is 8 and vertical height is 6. Area: 8 × 6/2 = 24.
A line through (2, 5) is perpendicular to the segment joining (-1, -2) and (3, 6). Find its y-intercept. :: 6 :: Segment slope: 8/4 = 2. Perpendicular slope: -1/2. Thus 5 = -1 + b, giving b = 6.
A point (x, 4) is 5 units from (2, 0). Find the smaller possible x. :: -1 :: (x - 2)^2 + 16 = 25 gives x - 2 = ±3, so x = -1 or 5. The smaller is -1.
""")
add(10, 1, """
Solve |2x - 3| = 7. Enter both roots in increasing order. :: -2, 5 :: 2x - 3 = ±7 gives x = 5 or -2.
For f(x) = 2x + k when x < 3 and f(x) = x^2 - 1 when x ≥ 3, find k so the two pieces meet at x = 3. :: 2 :: Both values must be 8 at the join. 6 + k = 8 gives k = 2.
Find the minimum value of f(x) = 3|x - 4| - 7, restricted to 0 ≤ x ≤ 2. :: -1 :: On this domain x is left of 4, so f decreases toward x = 2. f(2) = 6 - 7 = -1.
Solve |x + 2| < 5. Enter the compound inequality. :: -7 < x < 3 :: -5 < x + 2 < 5. Subtract 2 throughout to obtain -7 < x < 3.
A parking fee is 6 dollars for 0 < t ≤ 2 hours and 6 + 2.5(t - 2) dollars for t > 2. A driver pays 14.75 dollars. Find t. :: 5.5 :: Use the second piece: 2.5(t - 2) = 8.75, so t - 2 = 3.5 and t = 5.5.
""")
add(10, 2, """
Factor 6x^2 - 7x - 3. Choices: A) (3x + 1)(2x - 3) | B) (3x - 1)(2x + 3) | C) (6x + 1)(x - 3) | D) (2x + 1)(3x - 3) Answer with the letter only. :: A :: Expanding A gives 6x^2 - 9x + 2x - 3 = 6x^2 - 7x - 3.
For x ≠ 3, simplify (x^2 - 9)/(x - 3) and evaluate at x = -5. :: -2 :: Factor numerator as (x - 3)(x + 3), giving x + 3. At -5 this equals -2.
Find k so that x^2 + kx + 49 is the square of x - 7. :: -14 :: (x - 7)^2 = x^2 - 14x + 49, so k = -14.
A rectangle has area 2x^2 + 11x + 12 and length 2x + 3, with x > 0. Find its width when x = 5. :: 9 :: Factor area as (2x + 3)(x + 4). Width is x + 4, hence 9.
Expand (2x - 3)^2 - (x + 4)(x - 4). Enter the coefficient of x^2, coefficient of x and constant in order. :: 3, -12, 25 :: 4x^2 - 12x + 9 - (x^2 - 16) = 3x^2 - 12x + 25.
""")
add(10, 3, """
A ball's height is h(t) = -5t^2 + 20t + 1 metres. What is its maximum height? :: 21 :: The vertex time is -20/(2 × -5) = 2. h(2) = -20 + 40 + 1 = 21.
A rectangle has perimeter 34 cm and area 60 square centimetres. Find its longer side. :: 12 :: Let sides be x and 17 - x. x(17 - x) = 60 gives (x - 5)(x - 12) = 0. Longer side: 12.
Find k so that x^2 - 6x + k = 0 has exactly one real root. :: 9 :: The discriminant is 36 - 4k. Set it to zero to get k = 9.
A quadratic has roots -2 and 5 and passes through (0, -20). Find its leading coefficient. :: 2 :: Write y = a(x + 2)(x - 5). At zero, -10a = -20, so a = 2.
Solve 2x^2 - 3x - 7 = 0. Give the larger root rounded to three decimal places. :: 2.766 :: The roots are (3 ± sqrt(65))/4. The larger is approximately 2.765564, rounding to 2.766.
""")
add(10, 4, """
Is (3 + sqrt(5))(3 - sqrt(5)) rational or irrational? :: rational :: The product is 9 - 5 = 4, an integer and therefore rational.
Find the smallest positive integer n such that sqrt(12n) is an integer. :: 3 :: 12 = 2^2 × 3. Multiply by 3 to get the square 36; no smaller positive multiplier works.
Let a = sqrt(2) + 1 and b = sqrt(2) - 1. Find ab. :: 1 :: The conjugate product is 2 - 1 = 1.
Which is irrational? Choices: A) sqrt(18)/sqrt(2) | B) sqrt(8) - sqrt(2) | C) sqrt(3) × sqrt(12) | D) (sqrt(5))^2 Answer with the letter only. :: B :: A = 3, B = sqrt(2), C = 6 and D = 5. Only B is irrational.
How many integers n satisfy 20 < n < 30 and make sqrt(n) irrational? :: 8 :: There are 9 integers from 21 through 29. Only 25 is a perfect square; the other 8 give irrational square roots.
""")
add(10, 5, """
Simplify (3 + 2i)(4 - 5i). Write a+bi. :: 22-7i :: Expand: 12 - 15i + 8i - 10i^2 = 22 - 7i.
Simplify (5 + i)/(2 - i). Write a+bi. :: 9/5+7/5i|1.8+1.4i :: Multiply by (2 + i)/(2 + i). The numerator is 9 + 7i and denominator is 5.
Evaluate i^2026 + i^2027. :: -1-i :: Exponents modulo 4 are 2 and 3, so the powers are -1 and -i.
If z = 4 - 3i, find z times its conjugate. :: 25 :: (4 - 3i)(4 + 3i) = 16 + 9 = 25.
Solve x^2 - 6x + 13 = 0. Enter the root with positive imaginary part. :: 3+2i :: Completing the square gives (x - 3)^2 = -4, so x = 3 ± 2i.
""")
add(10, 6, """
Evaluate 32^(3/5) × 16^(-1/2). :: 2 :: 32^(3/5) = 8 and 16^(-1/2) = 1/4. Product: 2.
For x > 0, simplify (x^(3/2) × x^(5/3))/x^(7/6). Enter the resulting exponent. :: 2 :: Add and subtract exponents: 9/6 + 10/6 - 7/6 = 12/6 = 2.
Solve 9^(x - 1) = 27^(2x - 3). :: 7/4 :: Rewrite with base 3: 2x - 2 = 6x - 9. Thus 4x = 7.
Solve sqrt(2x + 3) = x for real x. :: 3 :: Require x ≥ 0. Squaring gives x^2 - 2x - 3 = 0, with candidates 3 and -1. Only 3 satisfies the original.
Evaluate (81/16)^(3/4). Give a simplified fraction. :: 27/8 :: The fourth root is 3/2. Cubing gives 27/8.
""")
add(10, 7, """
A quantity grows by 44% every two years. What is its equivalent annual percentage growth rate under a constant exponential model? Enter only the number. :: 20 :: The annual factor is sqrt(1.44) = 1.2, corresponding to 20%.
A substance decreases from 320 g to 40 g in 15 hours exponentially. Find its half-life in hours. :: 5 :: 40/320 = 1/8, or three halvings. Each takes 15/3 = 5 hours.
An exponential model y = ab^t has y(2) = 45 and y(4) = 405, with b > 0. Find y(0). :: 5 :: b^2 = 9, so b = 3. Then a × 9 = 45 and a = 5.
A machine loses 10% of its current value annually. It begins at 20000 dollars. How many dollars of value are lost over three years? :: 5420 :: Remaining value: 20000(0.9)^3 = 14580. Loss: 5420.
A population doubles every 6 years. By what factor does it grow over 15 years? Give an exact expression using sqrt. :: 4sqrt(2)|4*sqrt(2) :: The factor is 2^(15/6) = 2^(5/2) = 4sqrt(2).
""")
add(10, 8, """
Similar triangles have areas 36 and 81 square units. A side in the smaller is 8. Find the corresponding larger side. :: 12 :: Length factor is sqrt(81/36) = 3/2. Side: 8 × 3/2 = 12.
An angle bisector in triangle ABC meets BC at D. AB = 10, AC = 15 and BC = 20. Find BD. :: 8 :: BD:DC = 10:15 = 2:3. BD is 2/5 of 20, or 8.
The altitude to the hypotenuse of a right triangle divides the hypotenuse into lengths 4 and 9. Find the altitude. :: 6 :: The altitude is the geometric mean: sqrt(4 × 9) = 6.
Two similar solids have volume ratio 8:125. Their smaller surface area is 48. Find the larger surface area. :: 300 :: Length ratio is 2:5; area ratio is 4:25. Larger area: 48 × 25/4 = 300.
A 1.8 m person casts a 2.4 m shadow. A tree's shadow is 14 m under the same sunlight on level ground. Find the tree's height. :: 10.5 :: Similar triangles give h/14 = 1.8/2.4. Thus h = 10.5 m.
""")
add(10, 9, """
An acute angle θ has tan θ = 3/4. Find sin θ. :: 3/5 :: Use a right triangle with legs 3 and 4, hypotenuse 5. Sine is 3/5.
A 10 m ladder reaches a wall at angle 60° to level ground. Find its vertical height exactly, using sqrt. :: 5sqrt(3)|5*sqrt(3) :: Height = 10 sin 60° = 10sqrt(3)/2 = 5sqrt(3) m.
A right triangle has hypotenuse 20 and one acute angle 30°. Find its area exactly, using sqrt. :: 50sqrt(3)|50*sqrt(3) :: The legs are 10 and 10sqrt(3). Area: (1/2)(10)(10sqrt(3)) = 50sqrt(3).
From a point 30 m from a tower, the angle of elevation is 38°. Find the tower height to the nearest tenth of a metre, ignoring eye height. :: 23.4 :: Height = 30 tan 38° ≈ 23.4386, rounding to 23.4 m.
A right triangle's legs differ by 7 cm and its hypotenuse is 13 cm. Find the shorter leg. :: 5 :: Let legs be x and x + 7. x^2 + (x + 7)^2 = 169 gives (x - 5)(x + 12) = 0. Positive root: 5.
""")
add(10, 10, """
A cone and cylinder share radius 3 and height 8. Find the coefficient of π in the cylinder's volume minus the cone's volume. :: 48 :: Cylinder: 72π. Cone: 24π. Difference: 48π.
A new sphere has twice the radius and 75% of the density of an original sphere. By what factor is its mass greater than the original mass? :: 6 :: Volume scales by 2^3 = 8. Mass is density times volume, so the mass factor is 0.75 × 8 = 6.
A solid metal cylinder has radius 2 cm, height 10 cm and density 7.5 g per cubic centimetre. Find its mass coefficient of π in grams. :: 300 :: Volume: 40π cubic centimetres. Mass: 7.5 × 40π = 300π grams.
A sphere of radius 3 fits inside a cylinder of radius 3 and height 6. What fraction of the cylinder's volume is occupied by the sphere? :: 2/3 :: Sphere volume: 36π. Cylinder volume: 54π. Ratio: 2/3.
Two similar solids have surface-area ratio 9:25. The smaller has volume 54. Find the larger volume. :: 250 :: Length ratio is 3:5, so volume ratio is 27:125. Larger volume: 54 × 125/27 = 250.
""")
add(10, 11, """
A circle has radius 12 cm and a sector angle of 75°. Find the coefficient of π in the sector's area. :: 30 :: Area = (75/360)π(12^2) = 30π.
A chord is 16 cm long and lies 6 cm from a circle's centre. Find the radius. :: 10 :: Half the chord is 8 cm. Radius: sqrt(8^2 + 6^2) = 10 cm.
Two tangent segments from an external point have lengths 3x + 1 and 5x - 9. Find their common length. :: 16 :: Tangent segments are equal, so x = 5. Each is 16.
Opposite angles of a cyclic quadrilateral are (2x + 15)° and (3x - 10)°. Find the larger angle. :: 95 :: Their sum is 180°, so 5x + 5 = 180 and x = 35. Angles: 85° and 95°.
A sector has arc length 8π cm and radius 6 cm. Find its central angle in degrees. :: 240 :: θ = s/r = 4π/3 radians, or 240°.
""")
add(10, 12, """
For x^2 + y^2 - 6x + 8y - 11 = 0, find the radius. :: 6 :: Complete squares: (x - 3)^2 + (y + 4)^2 = 36. Radius: 6.
A parabola has focus (2, 5) and directrix y = -1. Find its vertex coordinates x, y. :: 2, 2 :: The vertex lies halfway between the focus and directrix along x = 2, at y = 2.
For (x - 1)^2 = 12(y + 2), find the focus coordinates x, y. :: 1, 1 :: Vertex is (1, -2) and 4p = 12, so p = 3. Focus: (1, 1).
A circle's diameter endpoints are (-2, 1) and (6, 7). Find its radius. :: 5 :: Diameter length is sqrt(8^2 + 6^2) = 10. Radius: 5.
For y^2 = -8x, find the x-coordinate of the focus. :: -2 :: Compare with y^2 = 4px. Here 4p = -8, so p = -2.
""")
add(10, 13, """
A bag has 5 red and 3 blue balls. Draw two without replacement. Find the probability they have different colours. :: 15/28 :: Red-blue or blue-red: (5/8)(3/7) + (3/8)(5/7) = 30/56 = 15/28.
A committee of 3 is selected from 4 teachers and 5 students. How many committees contain exactly one teacher? :: 40 :: Choose 1 of 4 teachers and 2 of 5 students: 4 × 10 = 40.
Events A and B have probabilities 0.6 and 0.5, with intersection 0.3. Find the probability of neither event. :: 0.2 :: Union: 0.6 + 0.5 - 0.3 = 0.8. Neither: 0.2.
Two independent devices fail with probabilities 0.1 and 0.2. Find the probability exactly one fails. :: 0.26 :: First only: 0.1 × 0.8 = 0.08. Second only: 0.9 × 0.2 = 0.18. Total: 0.26.
A fair die is rolled twice. Given that the sum is 8, what is the probability the first roll was 3? :: 1/5 :: The five equally likely pairs are (2,6), (3,5), (4,4), (5,3), (6,2). One begins with 3.
""")
add(11, 1, """
For P(x) = 2x^3 - x^2 + 4x - 7 and Q(x) = x^3 + 3x^2 - 2x + 5, find the coefficient of x^2 in 3P - 2Q. :: -9 :: The x^2 coefficient is 3(-1) - 2(3) = -9.
Expand (2x - 3)(x^2 + 4x - 5). What is the coefficient of x? :: -22 :: The x terms are -10x and -12x, giving -22x.
For f(x) = x^3 - 2x, find its average rate of change on [-2, 3]. :: 5 :: f(3) = 21 and f(-2) = -4. Rate: (21 + 4)/(3 + 2) = 5.
Find k so that (x + 2)(x^2 + kx + 3) has no x^2 term. :: -2 :: The x^2 coefficient is k + 2, which vanishes at k = -2.
Simplify (x + 1)^3 - (x - 1)^3 and evaluate at x = 4. :: 98 :: The difference is 6x^2 + 2. At x = 4 it is 96 + 2 = 98.
""")
add(11, 2, """
Factor x^4 - 5x^2 + 4 and give its real roots in increasing order. :: -2, -1, 1, 2 :: With u = x^2, u^2 - 5u + 4 = (u - 1)(u - 4). Thus x = ±1, ±2.
Find all positive real roots of 2x^3 - 3x^2 - 8x + 12 = 0. Enter them in increasing order. :: 3/2, 2 :: Grouping gives x^2(2x - 3) - 4(2x - 3) = (2x - 3)(x - 2)(x + 2). The positive roots are 3/2 and 2.
Factor x^3 + 8, then evaluate the quadratic factor at x = -1. :: 7 :: x^3 + 8 = (x + 2)(x^2 - 2x + 4). At -1 the quadratic is 1 + 2 + 4 = 7.
Find the sum of the first 6 terms of the geometric sequence 3, 6, 12, ... . :: 189 :: S_6 = 3(2^6 - 1)/(2 - 1) = 3 × 63 = 189.
The polynomial x^4 + kx^2 + 9 equals (x^2 + 3)^2. Find k. :: 6 :: Expanding gives x^4 + 6x^2 + 9, so k = 6.
""")
add(11, 3, """
Find k so that x - 2 is a factor of x^3 + kx^2 - 5x + 6. :: -1 :: Set f(2) = 0: 8 + 4k - 10 + 6 = 0, so 4k + 4 = 0 and k = -1.
Divide 2x^3 - 3x^2 + 4x - 5 by x - 2. Enter only the remainder. :: 7 :: By the remainder theorem f(2) = 16 - 12 + 8 - 5 = 7.
A polynomial leaves remainder 4 on division by x - 1 and remainder 10 on division by x - 3. Its remainder on division by (x - 1)(x - 3) is ax + b. Find a, b. :: 3, 1 :: a + b = 4 and 3a + b = 10. Subtract to get a = 3, then b = 1.
If P(x) = (x + 2)(3x^2 - x + 4) + 7, find P(-2) without expanding. :: 7 :: The product vanishes at x = -2, leaving the remainder 7.
Divide x^4 - 16 by x - 2. What is the quotient evaluated at x = 2? :: 32 :: The quotient is x^3 + 2x^2 + 4x + 8. At 2 it is 8 + 8 + 8 + 8 = 32.
""")
add(11, 4, """
For f(x) = -(x + 2)^2(x - 1)^3, at which real zero does the graph cross the x-axis? :: 1 :: Odd multiplicity 3 at x = 1 causes crossing. Even multiplicity 2 at -2 causes touching.
Find the intervals where (x + 3)(x - 1) > 0. Choices: A) -3 < x < 1 | B) x < -3 or x > 1 | C) x ≤ -3 or x ≥ 1 | D) all real x Answer with the letter only. :: B :: The two factors have the same sign outside the roots. Strict positivity excludes the endpoints.
A monic cubic has roots -2, 1 and 4. Find its y-intercept. :: 8 :: f(x) = (x + 2)(x - 1)(x - 4). f(0) = 2(-1)(-4) = 8.
A polynomial has a zero at -1 of multiplicity 3 and at 2 of multiplicity 2, with no other zeros. What is its degree? :: 5 :: The multiplicities sum to 3 + 2 = 5.
For f(x) = -2(x - 3)^2(x + 1), find f(0) and state the sign of f(x) for x > 3. Choices: A) -18 and negative | B) 18 and positive | C) -18 and positive | D) 18 and negative Answer with the letter only. :: A :: f(0) = -2 × 9 × 1 = -18. For x > 3 all factors except -2 are positive, so f is negative.
""")
add(11, 5, """
Solve log_2(x - 1) + log_2(x - 3) = 3 for real x. :: 5 :: Domain x > 3. Combine logs: (x - 1)(x - 3) = 8, giving x = 5 or -1. Only 5 is valid.
Solve 3e^(2x) = 21. Give an exact expression using ln. :: ln(7)/2 :: Divide by 3: e^(2x) = 7. Take natural logs: 2x = ln 7.
Evaluate log_3(81) - 2log_3(1/3) + log_3(sqrt(3)). :: 6.5|13/2 :: The three contributions are 4, 2 and 1/2. Total: 13/2.
A quantity follows Q(t) = 500e^(-0.2t). When does it reach 100? Give t to the nearest hundredth. :: 8.05 :: e^(-0.2t) = 1/5, so t = ln(5)/0.2 ≈ 8.04719, rounding to 8.05.
For positive x, log_5(x) = 2log_5(3) - log_5(9/5). Find x. :: 5 :: Combine: log_5(9/(9/5)) = log_5(5). Thus x = 5.
""")
add(11, 6, """
The point (6, -2) lies on y = f(x). Find the corresponding point on y = -3f(2(x - 1)) + 5. Enter x, y. :: 4, 11 :: Set 2(x - 1) = 6 to get x = 4. Output: -3(-2) + 5 = 11.
Find the least x in the domain of y = sqrt(5 - 2x) + 1. Choices: A) 0 | B) 2.5 | C) -2.5 | D) there is no least x Answer with the letter only. :: D :: Require x ≤ 2.5. The domain extends without bound to the left, so it has no least x.
If f is odd and f(3) = -4, evaluate 2f(-3) - f(3). :: 12 :: Oddness gives f(-3) = 4. Thus 2 × 4 - (-4) = 12.
For g(x) = -2(x + 3)^2 + 7, find its maximum value and the input where it occurs. Enter value, input. :: 7, -3 :: The squared term is nonnegative, so its negative multiple is at most zero. Maximum 7 occurs at x = -3.
The range of f is [-2, 5]. Find the lower and upper endpoints of the range of g(x) = -3f(x) + 4. :: -11, 10 :: Multiplication by -3 reverses the bounds, giving [-15, 6]. Add 4 to obtain [-11, 10].
""")
add(11, 7, """
Solve 2/(x - 1) + 1/(x + 1) = 1 for real x. Enter both roots in increasing order. :: (3-sqrt(17))/2, (3+sqrt(17))/2 :: Exclude ±1. Multiply by x^2 - 1: 3x + 1 = x^2 - 1, giving x^2 - 3x - 2 = 0. Both quadratic roots are valid.
Solve sqrt(x + 6) = x for real x. :: 3 :: Require x ≥ 0. Squaring gives x^2 - x - 6 = 0, with roots 3 and -2. Only 3 is valid.
Solve y = x^2 - 2 and y = 2x + 1. Enter the x-values in increasing order. :: -1, 3 :: x^2 - 2 = 2x + 1 gives (x - 3)(x + 1) = 0.
Solve sqrt(2x + 9) - 3 = x for real x. Enter roots in increasing order. :: 0 :: Squaring sqrt(2x + 9) = x + 3 gives x(x + 4) = 0. The candidate -4 makes the right side negative, so only 0 works.
Two positive numbers differ by 3 and their squares sum to 89. Find the smaller number. :: 5 :: x^2 + (x + 3)^2 = 89 gives x^2 + 3x - 40 = 0. The positive solution is 5.
""")
add(11, 8, """
In a triangle, two sides are 7 and 9 and their included angle is 60°. Find the third side exactly using sqrt. :: sqrt(67) :: Law of cosines: c^2 = 49 + 81 - 2 × 7 × 9 × 1/2 = 67.
If sin θ = 5/13 and θ is in quadrant II, find tan θ. :: -5/12 :: Cosine is -12/13 in quadrant II. Tangent is (5/13)/(-12/13) = -5/12.
For y = -3sin(2x - π) + 4, find the amplitude and period. Enter amplitude, period. :: 3, pi :: Amplitude is |-3| = 3. Period is 2π/2 = π.
A sinusoidal height varies between 2 m and 18 m with period 12 seconds, starting at its minimum. Find its height after 3 seconds. :: 10 :: The midline is 10 m. Three seconds is one quarter of a period after the minimum, reaching the midline.
Solve 2cos x = -1 on 0 ≤ x < 2π. Enter solutions in increasing order using pi. :: 2pi/3, 4pi/3 :: Cosine equals -1/2 in quadrants II and III, at 2π/3 and 4π/3.
""")
add(11, 9, """
A product has revenue R(x) = 50x and cost C(x) = x^2 + 10x + 300. Find the maximum profit. :: 100 :: Profit is -x^2 + 40x - 300 = -(x - 20)^2 + 100. Maximum: 100.
A model h(t) = -5t^2 + 20t gives height until return to ground. What is the upper endpoint of its physical time domain starting at t = 0? :: 4 :: h(t) = -5t(t - 4) has zeros 0 and 4. The flight domain is [0, 4].
Solve V = πr^2h for positive r, then find r if V = 180π and h = 5. :: 6 :: r = sqrt(V/(πh)) = sqrt(180/5) = sqrt(36) = 6.
A printing model has cost C(n) = 120 + 0.08n dollars. What is the cost per page for 1500 pages? :: 0.16 :: Total cost: 120 + 0.08 × 1500 = 240 dollars. Average: 240/1500 = 0.16 dollars per page.
A linear model starts at 80 and decreases by 6 per day; another starts at 20 and increases by 4 per day. At what day do the predictions agree? :: 6 :: 80 - 6t = 20 + 4t gives 10t = 60 and t = 6.
""")
add(11, 10, """
A school surveys only students leaving its library to estimate school-wide reading time. What is the main concern? Choices: A) random assignment | B) selection bias | C) too much blinding | D) a guaranteed causal effect Answer with the letter only. :: B :: Library users may read more than other students, so this sampling method may misrepresent the school.
A random sample of city residents is randomly assigned to two study methods. What do these two random steps support, respectively? Choices: A) causation then generalization | B) generalization then causation | C) neither | D) guaranteed identical results Answer with the letter only. :: B :: Random sampling supports population generalization; random assignment helps isolate the treatment's causal effect.
Students choose whether to attend tutoring. Those attending score higher. Which conclusion is justified? Choices: A) tutoring definitely caused the difference | B) motivation cannot matter | C) an association exists but self-selection may confound it | D) the groups were randomly assigned Answer with the letter only. :: C :: Attendance was chosen, so motivation or prior preparation may explain some of the difference.
A researcher compares two study methods by pairing students with similar prior scores and randomly assigning one of each pair to each method. What design is this? Choices: A) matched-pairs experiment | B) convenience sample | C) census | D) uncontrolled observation Answer with the letter only. :: A :: Matching controls prior achievement within pairs, and random assignment compares methods within each pair.
A survey invites 1000 randomly selected people, but only 120 respond. Why might results still be biased? Choices: A) random selection is never useful | B) respondents may differ systematically from nonrespondents | C) 120 responses always prove causation | D) all nonrespondents have identical views Answer with the letter only. :: B :: Random selection does not prevent nonresponse bias when response patterns relate to the surveyed opinions.
""")
add(11, 11, """
Let X be binomial with n = 5 and p = 0.4. Find P(X = 2). :: 0.3456 :: C(5,2)(0.4)^2(0.6)^3 = 10 × 0.16 × 0.216 = 0.3456.
Five independent items each have probability 0.1 of being defective. Find the probability at least one is defective. :: 0.40951 :: Complement: 1 - 0.9^5 = 1 - 0.59049 = 0.40951.
A binomial variable has mean 12 and n = 30. Find its variance. :: 7.2 :: p = 12/30 = 0.4. Variance: np(1 - p) = 30 × 0.4 × 0.6 = 7.2.
Let X be binomial with n = 4 and p = 0.5. Find P(X ≥ 3). :: 5/16|0.3125 :: There are C(4,3) + C(4,4) = 5 favourable binary sequences among 16.
Ten cards are drawn without replacement from a deck. Is the number of aces exactly binomial? Answer yes or no. :: no :: Without replacement, success probabilities change and draws are dependent, violating binomial assumptions.
""")
add(11, 12, """
Scores are normally distributed with mean 70 and standard deviation 8. Find the z-score for 86. :: 2 :: z = (86 - 70)/8 = 2.
A normal variable has mean 100 and standard deviation 15. The 90th-percentile standard-normal z-value is 1.2816. Find its 90th percentile to the nearest tenth. :: 119.2 :: x = 100 + 15 × 1.2816 = 119.224, rounding to 119.2.
A normal distribution has mean 50. A score of 62 has z = 1.5. Find the standard deviation. :: 8 :: 1.5 = (62 - 50)/σ gives σ = 12/1.5 = 8.
For standard normal Z, use P(Z ≤ 1) = 0.8413 and P(Z ≤ -1) = 0.1587. Find P(-1 < Z < 1). :: 0.6826 :: Subtract cumulative probabilities: 0.8413 - 0.1587 = 0.6826.
Exam A has mean 60 and standard deviation 10; Exam B has mean 75 and standard deviation 5. A score of 80 on A has the same z-score as what score on B? :: 85 :: On A, z = 2. Matching on B gives 75 + 2 × 5 = 85.
""")
add(11, 13, """
For f(x) = (x^2 - 9)/(x^2 - x - 6), find the coordinates of its removable hole. Enter x, y. :: 3, 6/5 :: Factor and cancel x - 3: f(x) = (x + 3)/(x + 2), but x = 3 remains excluded. The hole is (3, 6/5).
Solve 1/(x - 1) + 1/(x + 1) = 3/4. Enter roots in increasing order. :: -1/3, 3 :: Combine to 2x/(x^2 - 1) = 3/4, giving 3x^2 - 8x - 3 = 0. Roots are -1/3 and 3, both allowed.
For f(x) = (2x^2 + 3x - 2)/(x^2 - 4), find its horizontal asymptote's y-value. :: 2 :: Degrees are equal, so the limit at infinity is the leading coefficient ratio 2/1 = 2.
For x ≠ 0, 2, simplify 1/x + 2/(x - 2) and find its zero. :: 2/3 :: The combined numerator is x - 2 + 2x = 3x - 2. It vanishes at x = 2/3, an allowed input.
Six friends share a bill. If two more friends join, each pays 5 dollars less. What is the total bill? :: 120 :: B/6 - B/8 = 5 gives B/24 = 5, so B = 120.
""")
add(12, 1, """
Let f(x) = sqrt(x - 1) and g(x) = 2x + 3. What is the least x in the domain of f(g(x))? :: -1 :: The radicand is 2x + 2, requiring x ≥ -1.
Let f(x) = (3x - 2)/(x + 4), x ≠ -4. Find f^-1(2). :: 10 :: Solve (3x - 2)/(x + 4) = 2: 3x - 2 = 2x + 8, so x = 10.
Let f(x) = (x - 2)^2 with domain x ≥ 2. Find f^-1(49). :: 9 :: The inverse uses the positive square root: 2 + sqrt(49) = 9.
Let f(x) = 2x + 1 and g(x) = x^2 - 3. Solve f(g(x)) = 13. Enter real roots in increasing order. :: -3, 3 :: 2(x^2 - 3) + 1 = 13 gives x^2 = 9, so x = ±3.
For f(x) = 1/(x - 2) and g(x) = (x + 1)/(x - 1), find all excluded real inputs of f(g(x)). Enter them in increasing order. :: 1, 3 :: g is undefined at 1. Also g(x) = 2 at x = 3, making f undefined. Both must be excluded.
""")
add(12, 2, """
Solve 2sin^2(x) - sin(x) - 1 = 0 on 0 ≤ x < 2π. Enter solutions in increasing order using pi. :: pi/2, 7pi/6, 11pi/6 :: Factor as (2sin x + 1)(sin x - 1). Thus sin x = 1 or -1/2, giving the three listed angles.
If sin θ = 3/5 and θ is in quadrant II, find sin(2θ). :: -24/25 :: Cos θ = -4/5. Double angle gives 2 × 3/5 × (-4/5) = -24/25.
Find arccos(cos(7π/6)) in radians using pi. :: 5pi/6 :: The principal arccos range is [0, π]. Both 7π/6 and 5π/6 have cosine -sqrt(3)/2, so the principal angle is 5π/6.
A triangle has sides 5 and 8 with included angle 60°. Find the third side. :: 7 :: c^2 = 25 + 64 - 2 × 5 × 8 × 1/2 = 49. Thus c = 7.
For h(t) = 10 + 4cos((π/6)(t - 2)), find the first t ≥ 0 at which the minimum occurs. :: 8 :: Minimum occurs when the cosine argument is π + 2kπ, giving t = 8 + 12k. The first nonnegative time is 8.
""")
add(12, 3, """
Evaluate (1 + i)^8. :: 16 :: Modulus is sqrt(2) and argument π/4. The eighth power has modulus 16 and argument 2π, so it equals 16.
Find the modulus of (3 - 4i)/(1 + i). Give an exact expression using sqrt. :: 5sqrt(2)/2|5/sqrt(2)|5*sqrt(2)/2 :: The quotient modulus is 5/sqrt(2) = 5sqrt(2)/2.
A monic real cubic has roots 2 and 1 + 3i. Find its constant term. :: -20 :: The third root is 1 - 3i. The product of roots is 2(1 + 9) = 20, so the constant is -20.
The cube roots of 8 have equal modulus. Find the root with positive imaginary part in a+bi form using sqrt. :: -1+sqrt(3)i :: The roots have modulus 2 and arguments 0, 2π/3, 4π/3. The positive-imaginary root is -1 + sqrt(3)i.
Solve z^2 = -7 + 24i. Enter the root with positive real part. :: 3+4i :: (3 + 4i)^2 = 9 - 16 + 24i = -7 + 24i. The other root is -3 - 4i.
""")
add(12, 4, """
For f(x) = (x^2 - 4)/(x^2 - 3x + 2), find the vertical asymptote and hole x-coordinates, in that order. :: 1, 2 :: Factor: (x - 2)(x + 2)/[(x - 1)(x - 2)]. The uncancelled denominator gives asymptote x = 1; the cancelled factor gives a hole at x = 2.
One pipe fills a tank in 6 hours and another in 4 hours. If both work together, how many hours are needed? :: 12/5|2.4 :: Combined rate is 1/6 + 1/4 = 5/12 tank/hour. Time is 12/5 hours.
A vehicle travels equal distances at 40 and 60 km/h without stopping. Find its average speed. :: 48 :: For distance d each way, average speed is 2d/(d/40 + d/60) = 48 km/h.
Solve 3/(x - 2) - 2/x = 1, excluding original denominator zeros. Enter roots in increasing order. :: -1, 4 :: Multiply by x(x - 2): 3x - 2(x - 2) = x(x - 2). Thus x^2 - 3x - 4 = 0, giving -1 and 4.
Find the slant asymptote of f(x) = (2x^2 + 3x + 5)/(x + 1). Enter the equation. :: y=2x+1 :: Polynomial division gives 2x + 1 + 4/(x + 1). The remainder term tends to zero, leaving y = 2x + 1.
""")
add(12, 5, """
For (x - 2)^2/25 + (y + 1)^2/9 = 1, find the foci's coordinates. Enter left focus x, y, then right focus x, y. :: -2, -1, 6, -1 :: a = 5, b = 3 and c = sqrt(25 - 9) = 4. From centre (2, -1), move 4 left and right.
A hyperbola x^2/16 - y^2/9 = 1 has foci at (±c, 0). Find c. :: 5 :: For a hyperbola, c^2 = a^2 + b^2 = 16 + 9 = 25. Thus c = 5.
An ellipse has foci (±3, 0) and passes through (0, 4). Find the length of its major axis. :: 10 :: b = 4 and c = 3. a^2 = 16 + 9 = 25, so major-axis length is 2a = 10.
For (y - 1)^2/9 - (x + 2)^2/16 = 1, find the positive slope of an asymptote. :: 3/4 :: For a vertical hyperbola, y - 1 = ±(3/4)(x + 2). Positive slope: 3/4.
A parabola has vertex (1, -2) and focus (1, 1). Find its y-coordinate when x = 7. :: 1 :: p = 3, so (x - 1)^2 = 12(y + 2). At x = 7, 36 = 12(y + 2), giving y = 1.
""")
add(12, 6, """
Let u = (3, -4) and v = (-2, 5). Find the magnitude of 2u + v. Give an exact integer. :: 5 :: 2u + v = (6, -8) + (-2, 5) = (4, -3). Its magnitude is 5.
A plane's air velocity is (180, 0) km/h and wind velocity is (0, -24) km/h. What is its displacement after 2.5 hours? Enter east and north components. :: 450, -60 :: Ground velocity is (180, -24). Multiply by 2.5 to get (450, -60) km.
Two forces of 10 N act at directions 30° and 150° from the positive x-axis. Find the magnitude of their resultant. :: 10 :: Horizontal components cancel. Each vertical component is 10sin30° = 5 N, so the resultant is 10 N upward.
For u = (a, 6) and v = (4, -2), find a so that u + 3v has zero horizontal component. :: -12 :: The horizontal component is a + 12. Set it to zero to get a = -12.
A vector from A(-3, 2) to B(5, -4) is scaled to unit length. Enter its x and y components as simplified fractions. :: 4/5, -3/5 :: The vector is (8, -6), with magnitude 10. Divide by 10 to get (4/5, -3/5).
""")
add(12, 7, """
Let A = [[2, 1], [3, 2]]. Find the bottom-left entry of A^-1. :: -3 :: det(A) = 4 - 3 = 1. The inverse is [[2, -1], [-3, 2]], with bottom-left entry -3.
Let A = [[1, 2], [0, 1]] and B = [[2, 0], [3, 1]]. Find the top-left entry of AB - BA. :: 6 :: AB has top-left 8 and BA has top-left 2. Difference: 6.
A linear map has matrix [[2, 1], [1, 3]]. A region has area 7. Find its image area. :: 35 :: Determinant is 6 - 1 = 5. Areas scale by its absolute value, so 7 × 5 = 35.
For A = [[k, 2], [3, 6]], find k for which A has no inverse. :: 1 :: Singularity requires det(A) = 6k - 6 = 0, giving k = 1.
Using column vectors, first apply [[2, 0], [0, 3]], then [[0, -1], [1, 0]] to (1, 2). Enter the final x, y. :: -6, 2 :: First scaling gives (2, 6). The subsequent 90° counterclockwise rotation gives (-6, 2).
""")
add(12, 8, """
How many distinct arrangements of the letters in BANANA are possible? :: 60 :: There are 6 letters with A repeated 3 times and N twice. Count: 6!/(3!2!) = 60.
A committee of 4 is chosen from 5 women and 4 men. How many committees contain at least 2 women? :: 105 :: Count 2, 3 or 4 women: C(5,2)C(4,2) + C(5,3)C(4,1) + C(5,4) = 60 + 40 + 5 = 105.
A box has 4 red and 6 blue balls. Three are drawn without replacement. Find the probability exactly two are red. :: 3/10 :: C(4,2)C(6,1)/C(10,3) = 36/120 = 3/10.
A game costs 4 dollars. It pays 20 dollars with probability 0.1, 5 dollars with probability 0.2 and zero otherwise. Find the expected net gain in dollars. :: -1 :: Expected payout: 20 × 0.1 + 5 × 0.2 = 3 dollars. Subtract the 4-dollar cost to get -1.
Factory A makes 60% of items and has a 2% defect rate. Factory B makes 40% and has a 5% defect rate. Given a defective item, find the probability it came from B. :: 5/8 :: B-defective probability: 0.4 × 0.05 = 0.02. Total defective: 0.012 + 0.02 = 0.032. Ratio: 0.02/0.032 = 5/8.
""")
add(12, 9, """
An arithmetic series has first term 7, last term 82 and common difference 5. Find its sum. :: 712 :: There are (82 - 7)/5 + 1 = 16 terms. Sum: 16(7 + 82)/2 = 712.
Find the sum of the infinite geometric series 12 - 4 + 4/3 - 4/9 + ... . :: 9 :: First term is 12 and ratio -1/3 has magnitude less than 1. Sum: 12/(1 + 1/3) = 9.
Find the coefficient of x^3 in (2x - 1)^5. :: 80 :: Choose three factors of 2x and two of -1: C(5,3)2^3(-1)^2 = 80.
Evaluate the sum from k = 2 to 6 of 3 × 2^(k - 1). :: 186 :: Terms are 6, 12, 24, 48, 96. Their sum is 6(2^5 - 1) = 186.
A geometric series has first term 5 and ratio 2. What is the least number of terms needed for its sum to exceed 1000? :: 8 :: S_n = 5(2^n - 1). S_7 = 635, while S_8 = 1275. Thus 8 terms are needed.
""")
add(12, 10, """
Evaluate lim as x approaches 4 of (sqrt(x + 5) - 3)/(x - 4). :: 1/6 :: Rationalizing gives 1/(sqrt(x + 5) + 3) for x ≠ 4. Substitute x = 4 to get 1/6.
Let f(x) = (x^2 - 9)/(x - 3) for x ≠ 3 and f(3) = k. Find k that makes f continuous at 3. :: 6 :: For nearby x, f(x) = x + 3. Its limit is 6, so continuity requires k = 6.
Evaluate lim as x approaches 0 of sin(5x)/sin(2x), with angles in radians. :: 5/2 :: Rewrite as (5/2)[sin(5x)/(5x)]/ [sin(2x)/(2x)]. Both bracketed factors approach 1.
Evaluate lim as x approaches positive infinity of (3x^2 - x)/(2x^2 + 7). :: 3/2 :: Divide numerator and denominator by x^2. Vanishing lower-order terms leave 3/2.
Let f(x) = ax + 1 for x < 2 and f(x) = x^2 - 1 for x ≥ 2. Find a that makes f continuous at 2. :: 1 :: The right value and right limit are 3. Set the left limit 2a + 1 equal to 3, giving a = 1.
""")
