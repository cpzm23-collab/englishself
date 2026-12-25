COMIC = [
 [["🙋","I am a student.","am은 '=' 역할. 나 = 학생!"],["👧","She is my sister.","한 명(she)이면 is!"],["👨‍👩‍👧","We are a family.","여럿(we)이면 are!"]],
 [["🙋⚽","I play soccer.","나(I)는 그냥 play."],["👦⚽","He plays soccer.","한 명(he)이면 -s 모자! plays"],["👦🥕","He doesn't like carrots.","아니라고 할 땐 doesn't + 원형"]],
 [["📅🍕","We ate pizza last night.","지난 일이면 과거! eat → ate"],["⚽📆","We played soccer.","대부분은 -ed 도장 쾅!"],["😴❓","Did you sleep well?","물어볼 땐 Did + 원형"]],
 [["👀❄️","Look! It is snowing.","지금 눈 오는 중! is + -ing"],["📖📞","I was reading.","그때 하던 중이면 was + -ing"],["🏃","He is running.","run은 n을 하나 더: running"]],
 [["🚲💪","I can ride a bike.","can = 할 수 있어"],["🚦🛑","You must stop.","must = 꼭 해야 해"],["☀️🗓️","It will be sunny.","will = 앞으로 그럴 거야"]],
 [["🐭🐱","A cat is bigger than a mouse.","둘을 비교하면 -er than"],["🥇🏃‍♀️","She is the fastest.","모두 중 1등이면 the -est"],["📦📦","This box is as big as that one.","똑같으면 as ~ as"]],
 [["🙋🍕","I want to eat pizza.","to eat = 먹는 것"],["🥤","I need something to drink.","to drink = 마실"],["📚✏️","I study to pass the test.","to pass = 통과하기 위해"]],
 [["🏊","Swimming is fun.","swim에 옷을 입혀 swimming = 수영하기"],["🎸😊","I enjoy playing the guitar.","enjoy 뒤엔 -ing"],["🎨👍","I'm good at drawing.","at 같은 전치사 뒤도 -ing"]],
 [["🏝️✈️","I have been to Jeju.","가 본 적 있어 (경험)"],["🏠📆","She has lived here since 2020.","그때부터 지금까지 쭉 (계속)"],["📝✅","I have just finished.","방금 막 끝냈어 (완료)"]],
 [["👦⚾🪟","Tom broke the window.","Tom이 주인공 (능동)"],["🪟💥","The window was broken.","창문이 주인공 → was broken"],["🎵❤️","The song is loved by many people.","사랑'받는' 쪽이면 be + p.p."]],
 [["🧑🇨🇦","I have a friend who lives in Canada.","사람이면 who 테이프"],["📱🛍️","This is the phone which I bought.","물건이면 which 테이프"],["😴💤","What I need is sleep.","what = ~하는 것"]],
 [["🐦💭","If I were a bird, I would fly.","상상이면 were + would"],["💸🚲","If I had money, I would buy a bike.","진짜로는 돈이 없다는 뜻!"],["🎸🙏","I wish I could play the guitar.","~라면 좋을 텐데"]],
 [["😂🎬", "The movie made me laugh.", "make + 나 + 원형: 웃게 만들었어"], ["👩‍👦🎮", "Mom let me play games.", "let = 하게 해 줬어"], ["🙏🧑", "I want you to come.", "want는 to와 함께!"]],
 [["👶💤", "Look at the sleeping baby.", "자는 = sleeping"], ["🪟💥", "I found a broken window.", "깨진 = broken"], ["🚶🏠", "Walking home, I met Mina.", "걸어가다가 = Walking"]],
 [["🏠💤", "This is the house where I live.", "장소 + where"], ["📅🤝", "I remember the day when we met.", "때 + when"], ["⏰❓", "Tell me why you were late.", "이유 + why"]],
 [["📚😢", "If I had studied, I would have passed.", "그때 했더라면…"], ["🙉💭", "I wish I had listened to you.", "들었더라면 좋았을 텐데"], ["🤓🗣️", "He talks as if he knew everything.", "아는 것처럼"]],
 [["👦🪟", "It was Tom that broke the window.", "바로 톰이야!"], ["📝💪", "I did finish my homework!", "진짜로 끝냈어"], ["🐟😲", "Never have I seen such a big fish.", "Never + have I"]],
 [["🤔✅", "We need a quick decision.", "a + 형용사 + 명사"], ["📄🔍", "Please read it carefully.", "동작 뒤엔 부사"], ["🏢🆗", "The room is available.", "be + 형용사"]],
 [["📋🗂️", "The list of names is on the desk.", "list 하나 → is"], ["🧑‍💼🪪", "Every employee has an ID.", "Every → has"], ["👥⏳", "A number of people are waiting.", "많은 사람 → are"]],
 [["❄️✈️", "The flight was delayed because of the snow.", "명사 앞 because of"], ["🌙💻", "Although it was late, she kept working.", "문장 앞 although"], ["📵🗓️", "Turn off your phone during the meeting.", "명사 앞 during"]],
 [["📧🙏", "Could you send me the file?", "Could you = 정중하게"], ["🪟🌬️", "Would you mind closing the window?", "mind + -ing"], ["☕🛋️", "Why don't we take a break?", "제안: Why don't we"]],
 [["✉️✍️", "I'm writing to confirm our meeting.", "목적부터 말하기"], ["📎📄", "Please find attached the report.", "첨부합니다"], ["🙂📬", "I look forward to hearing from you.", "to + -ing!"]],
]

# 단어장(W): tools/words.txt (빈도순 한 목록, 1~500은 NGSL 1.2 CC BY-SA 4.0) → 50개씩 '자주 쓰는 단어 N단계'
# 한 줄 = 단어|뜻|그림|예문|해석. 붙는 것: [5] 다른 뜻 senses.txt, [6] 예문 더 examples.txt, [7] 동사 변화 forms.txt
from pathlib import Path as _P
_d = _P(__file__).parent
_rows = lambda f: [l.rstrip("\n").split("|") for l in open(_d / f, encoding="utf-8") if l.strip() and not l.startswith("#")] if (_d / f).exists() else []
_sn = {r[0]: [s.split(";") for s in r[1:]] for r in _rows("senses.txt")}
_ex = {r[0]: [s.split(";") for s in r[1:]] for r in _rows("examples.txt")}
_fm = {r[0]: r[1:4] for r in _rows("forms.txt")}
_wd = [tuple(r[:5]) + (_sn.get(r[0], []), _ex.get(r[0], []), _fm.get(r[0], [])) for r in _rows("words.txt")]
W = [(f"v{i//50+1}", f"자주 쓰는 단어 {i//50+1}단계", _wd[i:i+50]) for i in range(0, len(_wd), 50)]
# 말하기 > 대화 연습 (tools/talk.txt): '## 제목' 아래 줄마다 상대 말|해석|통과 단어|예시 답|예시 답 해석
T = []
for _l in (open(_d / "talk.txt", encoding="utf-8") if (_d / "talk.txt").exists() else []):
    _l = _l.rstrip("\n")
    if _l.startswith("## "): T.append((_l[3:].strip(), []))
    elif _l.strip() and not _l.startswith("#"): T[-1][1].append(_l.split("|"))

I = [
 ("i1","하루 생활",[
  ("get up","일어나다","⏰","I get up at seven.","나는 7시에 일어나."),
  ("wake up","잠에서 깨다","🌅","Wake up! It's late.","일어나! 늦었어."),
  ("go to bed","자러 가다","🛏️","I go to bed at ten.","나는 10시에 자러 가."),
  ("look for","~을 찾다","🔍","I'm looking for my key.","열쇠를 찾고 있어."),
  ("look at","~을 보다","👀","Look at the sky.","하늘을 봐."),
  ("look after","~을 돌보다","🍼","I look after my little brother.","나는 남동생을 돌봐."),
  ("take care of","~을 돌보다","🩹","Take care of your dog.","네 개를 잘 돌봐."),
  ("put on","~을 입다","🧥","Put on your coat.","코트 입어."),
  ("take off","~을 벗다","👟","Take off your shoes.","신발 벗어."),
  ("turn on","~을 켜다","📺","Turn on the TV.","TV 켜.")]),
 ("i2","be ~ 표현",[
  ("be good at","~을 잘하다","⚽","She is good at soccer.","그녀는 축구를 잘해."),
  ("be interested in","~에 관심이 있다","🔭","I'm interested in space.","나는 우주에 관심 있어."),
  ("be proud of","~을 자랑스러워하다","🏅","I'm proud of my sister.","나는 언니가 자랑스러워."),
  ("be afraid of","~을 무서워하다","🕷️","I'm afraid of spiders.","나는 거미가 무서워."),
  ("be late for","~에 늦다","⏱️","Don't be late for school.","학교에 늦지 마."),
  ("be full of","~로 가득하다","🧺","The box is full of toys.","상자에 장난감이 가득해."),
  ("be famous for","~로 유명하다","🍊","Jeju is famous for oranges.","제주는 귤로 유명해."),
  ("be ready to","~할 준비가 되다","🏃","I'm ready to go.","나 갈 준비 됐어."),
  ("be different from","~와 다르다","↔️","My bag is different from yours.","내 가방은 네 것과 달라."),
  ("be able to","~할 수 있다","💪","I am able to swim.","나는 수영할 수 있어.")]),
 ("i3","시간과 양",[
  ("a lot of","많은","🍬","I have a lot of candy.","나는 사탕이 많아."),
  ("at first","처음에는","1️⃣","At first, it was hard.","처음에는 어려웠어."),
  ("at last","마침내","🎉","At last, we won!","마침내 우리가 이겼어!"),
  ("for a while","잠시 동안","⏳","Wait for a while.","잠시 기다려."),
  ("these days","요즘","📅","I'm busy these days.","나는 요즘 바빠."),
  ("right now","지금 당장","🚨","Come here right now!","지금 당장 이리 와!"),
  ("in the future","미래에","🚀","I want to be a scientist in the future.","나는 미래에 과학자가 되고 싶어."),
  ("from now on","지금부터","➡️","I'll study hard from now on.","지금부터 열심히 공부할게."),
  ("after school","방과 후에","🏀","Let's play basketball after school.","방과 후에 농구하자."),
  ("all day","하루 종일","🌞","It rained all day.","하루 종일 비가 왔어.")]),
 ("i4","자주 쓰는 동사 묶음",[
  ("give up","포기하다","🏳️","Never give up!","절대 포기하지 마!"),
  ("find out","알아내다","🕵️","I found out the truth.","나는 진실을 알아냈어."),
  ("try on","입어 보다","👗","Can I try this on?","이거 입어 봐도 돼요?"),
  ("come back","돌아오다","🔙","Come back soon.","빨리 돌아와."),
  ("hurry up","서두르다","⏩","Hurry up! The bus is coming.","서둘러! 버스 온다."),
  ("get along with","~와 잘 지내다","🫂","I get along with my classmates.","나는 반 친구들과 잘 지내."),
  ("depend on","~에 의지하다","🤲","You can depend on me.","나한테 의지해도 돼."),
  ("pay attention to","~에 주의를 기울이다","👂","Pay attention to the teacher.","선생님 말씀에 집중해."),
  ("thanks to","~ 덕분에","🙌","Thanks to you, I passed.","네 덕분에 합격했어."),
  ("instead of","~ 대신에","🔄","Drink water instead of soda.","탄산음료 대신 물을 마셔.")]),
 ("i5","마음과 생각",[
  ("think about","~에 대해 생각하다","🤔","Think about it again.","그것에 대해 다시 생각해 봐."),
  ("worry about","~을 걱정하다","😟","Don't worry about me.","내 걱정은 하지 마."),
  ("care about","~에 마음을 쓰다","💞","I care about my friends.","나는 친구들을 아껴."),
  ("agree with","~와 같은 생각이다","🤝","I agree with you.","네 말에 동의해."),
  ("dream of","~을 꿈꾸다","🌠","I dream of being a singer.","나는 가수가 되는 걸 꿈꿔."),
  ("change one's mind","마음을 바꾸다","🔄","She changed her mind.","그녀는 마음을 바꿨어."),
  ("make sense","말이 되다","💡","That makes sense.","그거 말 되네."),
  ("feel like -ing","~하고 싶다","🍦","I feel like eating ice cream.","아이스크림 먹고 싶어."),
  ("can't wait to","빨리 ~하고 싶다","🤩","I can't wait to see you.","빨리 너를 보고 싶어."),
  ("be sure","확신하다","✅","Are you sure?","확실해?")]),
 ("i6","공부할 때",[
  ("take a test","시험을 보다","📝","We take a test tomorrow.","우리는 내일 시험을 봐."),
  ("do one's homework","숙제를 하다","📒","Do your homework first.","숙제 먼저 해."),
  ("hand in","제출하다","📤","Hand in your report today.","오늘 보고서를 내."),
  ("look up","(사전에서) 찾아보다","🔎","Look up the word.","그 단어를 찾아봐."),
  ("write down","적다","✏️","Write down the answer.","답을 적어."),
  ("raise one's hand","손을 들다","🙋","Raise your hand first.","먼저 손을 들어."),
  ("make a mistake","실수하다","❌","Everyone makes mistakes.","누구나 실수해."),
  ("learn by heart","외우다","🧠","Learn the poem by heart.","그 시를 외워."),
  ("take notes","필기하다","🗒️","Take notes in class.","수업 시간에 필기해."),
  ("sign up for","~에 신청하다","🖊️","I signed up for the art club.","나는 미술부에 신청했어.")]),
 ("i7","친구와 대화",[
  ("make friends","친구를 사귀다","🧑‍🤝‍🧑","It's easy to make friends here.","여기선 친구 사귀기 쉬워."),
  ("talk to","~에게 말하다","💬","Can I talk to you?","너랑 얘기 좀 할 수 있어?"),
  ("listen to","~을 듣다","🎧","Listen to me.","내 말 들어 봐."),
  ("say hello to","~에게 안부를 전하다","👋","Say hello to your mom.","어머니께 안부 전해 줘."),
  ("ask for","~을 부탁하다","🙏","Ask for help.","도움을 부탁해."),
  ("cheer up","힘내다","📣","Cheer up! You can do it.","힘내! 넌 할 수 있어."),
  ("calm down","진정하다","😌","Calm down and breathe.","진정하고 숨 쉬어."),
  ("keep in touch","연락하고 지내다","📲","Let's keep in touch.","계속 연락하고 지내자."),
  ("laugh at","~을 보고 웃다","😆","Don't laugh at me.","나 보고 웃지 마."),
  ("help out","거들다, 돕다","🧹","I helped out at home.","나는 집안일을 거들었어.")]),
 ("i8","장소와 이동",[
  ("get on","(탈것에) 타다","🚌","Get on the bus.","버스에 타."),
  ("get off","(탈것에서) 내리다","🚏","Get off at the next stop.","다음 정류장에서 내려."),
  ("go out","나가다, 외출하다","🚶","Let's go out for dinner.","저녁 먹으러 나가자."),
  ("come in","들어오다","🚪","Come in, please.","들어오세요."),
  ("arrive at","~에 도착하다","📍","We arrived at the station.","우리는 역에 도착했어."),
  ("get to","~에 도착하다","🏁","How can I get to the museum?","박물관에 어떻게 가요?"),
  ("on foot","걸어서","👣","I go to school on foot.","나는 걸어서 학교에 가."),
  ("on the way","가는 길에","🛤️","I met him on the way.","가는 길에 그를 만났어."),
  ("in front of","~ 앞에","🏪","Meet me in front of the store.","가게 앞에서 만나."),
  ("next to","~ 옆에","↔️","Sit next to me.","내 옆에 앉아.")]),
 ("i9","일상 표현",[
  ("have fun","재미있게 놀다","🎉","Have fun at the party!","파티에서 재밌게 놀아!"),
  ("have a good time","즐거운 시간을 보내다","😄","We had a good time.","우리는 즐거운 시간을 보냈어."),
  ("take a picture","사진을 찍다","📸","Let's take a picture.","사진 찍자."),
  ("take a walk","산책하다","🚶","I take a walk after dinner.","나는 저녁 먹고 산책해."),
  ("take a rest","쉬다","🛌","You need to take a rest.","너 좀 쉬어야 해."),
  ("make noise","시끄럽게 하다","📢","Don't make noise in the library.","도서관에서 떠들지 마."),
  ("go shopping","쇼핑하러 가다","🛍️","Let's go shopping on Saturday.","토요일에 쇼핑하러 가자."),
  ("do the dishes","설거지하다","🍽️","I did the dishes.","내가 설거지했어."),
  ("clean up","치우다","🧽","Clean up your room.","네 방 좀 치워."),
  ("set the table","상을 차리다","🍴","Can you set the table?","상 좀 차려 줄래?")]),
 ("i10","자주 쓰는 말 덩어리",[
  ("each other","서로","🫶","They help each other.","그들은 서로 도와."),
  ("one day","어느 날","📖","One day, a fox came.","어느 날 여우가 왔어."),
  ("of course","물론","👌","Of course I can.","물론 할 수 있지."),
  ("for example","예를 들어","👉","I like fruit, for example, apples.","나는 과일을 좋아해, 예를 들어 사과."),
  ("at once","즉시","⚡","Come here at once.","당장 이리 와."),
  ("at the same time","동시에","⏱️","We laughed at the same time.","우리는 동시에 웃었어."),
  ("as soon as","~하자마자","🏃","Call me as soon as you arrive.","도착하자마자 전화해."),
  ("a few","몇몇의 (셀 수 있는)","🍪","I have a few cookies.","나는 쿠키가 몇 개 있어."),
  ("a little","조금 (셀 수 없는)","🥄","Add a little milk.","우유를 조금 넣어."),
  ("more and more","점점 더","📈","It's getting more and more popular.","그건 점점 더 인기가 많아지고 있어.")]),
]
