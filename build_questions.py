import json

questions = [
    # 实习一
    {"id":1,"session":"实习一","diagnosis":"脾包膜玻璃样变性","images":["slide08_img2.png"],"slide":8},
    {"id":2,"session":"实习一","diagnosis":"肝脂肪变","images":["slide09_img2.jpg","slide09_img3.jpg"],"slide":9},
    {"id":3,"session":"实习一","diagnosis":"肝脂肪变","images":["slide10_img2.jpg"],"slide":10},
    {"id":4,"session":"实习一","diagnosis":"肾/脾小动脉玻璃样变","images":["slide11_img2.jpg"],"slide":11},
    {"id":5,"session":"实习一","diagnosis":"肾/脾小动脉玻璃样变","images":["slide12_img2.jpg"],"slide":12},
    # 实习二
    {"id":6,"session":"实习二","diagnosis":"肾贫血性梗死","images":["slide13_img2.jpg","slide13_img4.jpg"],"slide":13},
    {"id":7,"session":"实习二","diagnosis":"脾贫血性梗死","images":["slide14_img2.png"],"slide":14},
    {"id":8,"session":"实习二","diagnosis":"脑液化性坏死/脑脓肿","images":["slide15_img2.jpg"],"slide":15},
    {"id":9,"session":"实习二","diagnosis":"肾/脾贫血性梗死","images":["slide16_img2.jpg"],"slide":16},
    {"id":10,"session":"实习二","diagnosis":"淋巴结干酪样坏死/淋巴结结核","images":["slide17_img2.png","slide17_img3.png"],"slide":17},
    {"id":11,"session":"实习二","diagnosis":"肉芽组织","images":["slide18_img4.png"],"slide":18},
    # 实习三
    {"id":12,"session":"实习三","diagnosis":"脑出血","images":["slide19_img2.jpg"],"slide":19},
    {"id":13,"session":"实习三","diagnosis":"慢性肺淤血","images":["slide21_img2.jpg","slide21_img3.jpg"],"slide":21},
    {"id":14,"session":"实习三","diagnosis":"慢性肝淤血","images":["slide22_img2.jpg"],"slide":22},
    {"id":15,"session":"实习三","diagnosis":"慢性肝淤血","images":["slide23_img2.png"],"slide":23},
    {"id":16,"session":"实习三","diagnosis":"慢性肝淤血","images":["slide24_img2.png","slide24_img3.png"],"slide":24},
    {"id":17,"session":"实习三","diagnosis":"瘤细胞栓塞","images":["slide25_img2.png"],"slide":25},
    # 实习五
    {"id":18,"session":"实习五","diagnosis":"纤维蛋白性心包炎/绒毛心","images":["slide26_img1.jpg"],"slide":26},
    {"id":19,"session":"实习五","diagnosis":"急性化脓性阑尾炎","images":["slide27_img1.jpg"],"slide":27},
    {"id":20,"session":"实习五","diagnosis":"纤维蛋白性心包炎","images":["slide28_img2.jpg"],"slide":28},
    {"id":21,"session":"实习五","diagnosis":"急性化脓性阑尾炎","images":["slide29_img0.png","slide29_img3.png","slide29_img4.png"],"slide":29},
    {"id":22,"session":"实习五","diagnosis":"异物肉芽肿","images":["slide30_img2.png","slide30_img3.jpg"],"slide":30},
    {"id":23,"session":"实习五","diagnosis":"皮肤乳头状瘤","images":["slide44_img2.jpg","slide44_img3.png","slide44_img4.png"],"slide":44},
    # 实习六
    {"id":24,"session":"实习六","diagnosis":"皮肤乳头状瘤","images":["slide31_img1.jpg"],"slide":31},
    {"id":25,"session":"实习六","diagnosis":"宫颈鳞状细胞癌","images":["slide32_img2.jpg"],"slide":32},
    {"id":26,"session":"实习六","diagnosis":"食管鳞状细胞癌","images":["slide33_img2.jpg"],"slide":33},
    {"id":27,"session":"实习六","diagnosis":"肠腺癌","images":["slide34_img2.jpg","slide34_img3.jpg"],"slide":34},
    {"id":28,"session":"实习六","diagnosis":"乳腺癌","images":["slide35_img2.jpg","slide35_img3.jpg"],"slide":35},
    {"id":29,"session":"实习六","diagnosis":"肺癌","images":["slide36_img2.jpg"],"slide":36},
    {"id":30,"session":"实习六","diagnosis":"肝癌","images":["slide37_img2.jpg"],"slide":37},
    {"id":31,"session":"实习六","diagnosis":"骨肉瘤","images":["slide38_img2.jpg","slide38_img3.jpg"],"slide":38},
    {"id":32,"session":"实习六","diagnosis":"脂肪瘤","images":["slide39_img2.jpg"],"slide":39},
    {"id":33,"session":"实习六","diagnosis":"子宫平滑肌瘤","images":["slide40_img2.jpg"],"slide":40},
    {"id":34,"session":"实习六","diagnosis":"乳腺纤维腺瘤","images":["slide41_img2.jpg"],"slide":41},
    {"id":35,"session":"实习六","diagnosis":"鳞状细胞癌","images":["slide42_img2.png","slide42_img3.jpg"],"slide":42},
    {"id":36,"session":"实习六","diagnosis":"腺癌","images":["slide43_img2.jpg","slide43_img3.jpg"],"slide":43},
    {"id":37,"session":"实习六","diagnosis":"淋巴结转移性癌","images":["slide45_img2.jpg","slide45_img3.jpg"],"slide":45},
    # 实习九
    {"id":38,"session":"实习九","diagnosis":"动脉粥样硬化","images":["slide46_img2.jpg"],"slide":46},
    {"id":39,"session":"实习九","diagnosis":"颗粒性固缩肾","images":["slide47_img2.jpg","slide47_img3.jpg"],"slide":47},
    {"id":40,"session":"实习九","diagnosis":"动脉粥样硬化","images":["slide48_img2.jpg"],"slide":48},
    {"id":41,"session":"实习九","diagnosis":"动脉粥样硬化","images":["slide49_img2.png","slide49_img3.jpg"],"slide":49},
    # 实习十
    {"id":42,"session":"实习十","diagnosis":"风湿性心脏病","images":["slide50_img2.jpg","slide50_img3.jpg"],"slide":50},
    {"id":43,"session":"实习十","diagnosis":"病毒性心肌炎","images":["slide51_img2.png"],"slide":51},
    # 实习十一
    {"id":44,"session":"实习十一","diagnosis":"大叶性肺炎","images":["slide52_img2.jpg"],"slide":52},
    {"id":45,"session":"实习十一","diagnosis":"小叶性肺炎","images":["slide53_img2.jpg"],"slide":53},
    {"id":46,"session":"实习十一","diagnosis":"大叶性肺炎","images":["slide54_img2.png","slide54_img3.jpg"],"slide":54},
    {"id":47,"session":"实习十一","diagnosis":"小叶性肺炎","images":["slide55_img2.png","slide55_img3.png"],"slide":55},
    # 实习十二
    {"id":48,"session":"实习十二","diagnosis":"胃癌","images":["slide56_img2.jpg","slide56_img3.jpg"],"slide":56,"note":"VS胃溃疡"},
    {"id":49,"session":"实习十二","diagnosis":"良性溃疡","images":["slide57_img2.jpg"],"slide":57},
    # 实习十三
    {"id":50,"session":"实习十三","diagnosis":"肝硬化","images":["slide58_img2.jpg"],"slide":58},
    {"id":51,"session":"实习十三","diagnosis":"肝硬化","images":["slide59_img2.jpg"],"slide":59},
    {"id":52,"session":"实习十三","diagnosis":"肝癌","images":["slide60_img2.png","slide60_img3.jpg"],"slide":60},
    # 实习十四
    {"id":53,"session":"实习十四","diagnosis":"瘢痕性固缩肾/慢性肾盂肾炎","images":["slide61_img2.jpg"],"slide":61},
    {"id":54,"session":"实习十四","diagnosis":"急进性肾小球肾炎","images":["slide62_img2.jpg"],"slide":62},
    {"id":55,"session":"实习十四","diagnosis":"肾透明细胞性肾细胞癌","images":["slide63_img2.jpg"],"slide":63},
    # 实习十五
    {"id":56,"session":"实习十五","diagnosis":"结节性甲状腺肿","images":["slide64_img2.jpg"],"slide":64},
    {"id":57,"session":"实习十五","diagnosis":"甲状腺乳头状癌","images":["slide65_img2.jpg"],"slide":65},
    {"id":58,"session":"实习十五","diagnosis":"甲状腺乳头状癌","images":["slide66_img2.png","slide66_img3.jpg"],"slide":66},
    # 实习十六
    {"id":59,"session":"实习十六","diagnosis":"肺结核","images":["slide67_img2.jpg","slide67_img3.jpg"],"slide":67},
    {"id":60,"session":"实习十六","diagnosis":"肺结核","images":["slide68_img2.jpg"],"slide":68},
    # 实习十七
    {"id":61,"session":"实习十七","diagnosis":"伤寒","images":["slide69_img2.jpg","slide69_img3.jpg"],"slide":69},
    {"id":62,"session":"实习十七","diagnosis":"血吸虫","images":["slide70_img2.jpg","slide70_img3.jpg"],"slide":70},
    # 实习十八
    {"id":63,"session":"实习十八","diagnosis":"流行性脑脊髓膜炎","images":["slide71_img2.jpg","slide71_img3.jpg"],"slide":71},
    {"id":64,"session":"实习十八","diagnosis":"流行性乙型脑炎","images":["slide72_img2.png","slide72_img3.jpg"],"slide":72},
]

with open(r'C:\Users\lenovo\pathology-quiz\questions.json', 'w', encoding='utf-8') as f:
    json.dump(questions, f, ensure_ascii=False, indent=2)
print(f'Total questions: {len(questions)}')
print('Saved to questions.json')
