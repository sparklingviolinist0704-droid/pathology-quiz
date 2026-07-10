const QUESTION_BANK = [
  {
    "id": 1,
    "session": "实习一",
    "images": [
      "slide08_img2.png"
    ],
    "slide": 8,
    "name": "脾包膜玻璃样变性"
  },
  {
    "id": 2,
    "session": "实习一",
    "images": [
      "slide09_img2.jpg",
      "slide09_img3.jpg"
    ],
    "slide": 9,
    "name": "肝脂肪变"
  },
  {
    "id": 3,
    "session": "实习一",
    "images": [
      "slide10_img2.jpg"
    ],
    "slide": 10,
    "name": "肝脂肪变"
  },
  {
    "id": 4,
    "session": "实习一",
    "images": [
      "slide11_img2.jpg"
    ],
    "slide": 11,
    "name": "肾/脾小动脉玻璃样变"
  },
  {
    "id": 5,
    "session": "实习一",
    "images": [
      "slide12_img2.jpg"
    ],
    "slide": 12,
    "name": "肾/脾小动脉玻璃样变"
  },
  {
    "id": 6,
    "session": "实习二",
    "images": [
      "slide13_img2.jpg",
      "slide13_img4.jpg"
    ],
    "slide": 13,
    "name": "肾贫血性梗死"
  },
  {
    "id": 7,
    "session": "实习二",
    "images": [
      "slide14_img2.png"
    ],
    "slide": 14,
    "name": "脾贫血性梗死"
  },
  {
    "id": 8,
    "session": "实习二",
    "images": [
      "slide15_img2.jpg"
    ],
    "slide": 15,
    "name": "脑液化性坏死/脑脓肿"
  },
  {
    "id": 9,
    "session": "实习二",
    "images": [
      "slide16_img2.jpg"
    ],
    "slide": 16,
    "name": "肾/脾贫血性梗死"
  },
  {
    "id": 10,
    "session": "实习二",
    "images": [
      "slide17_img2.png",
      "slide17_img3.png"
    ],
    "slide": 17,
    "name": "淋巴结干酪样坏死/淋巴结结核"
  },
  {
    "id": 11,
    "session": "实习二",
    "images": [
      "slide18_img4.png"
    ],
    "slide": 18,
    "name": "肉芽组织"
  },
  {
    "id": 12,
    "session": "实习三",
    "images": [
      "slide19_img2.jpg"
    ],
    "slide": 19,
    "name": "脑出血"
  },
  {
    "id": 13,
    "session": "实习三",
    "images": [
      "slide21_img2.jpg",
      "slide21_img3.jpg"
    ],
    "slide": 21,
    "name": "慢性肺淤血"
  },
  {
    "id": 14,
    "session": "实习三",
    "images": [
      "slide22_img2.jpg"
    ],
    "slide": 22,
    "name": "慢性肝淤血"
  },
  {
    "id": 15,
    "session": "实习三",
    "images": [
      "slide23_img2.png"
    ],
    "slide": 23,
    "name": "慢性肝淤血"
  },
  {
    "id": 16,
    "session": "实习三",
    "images": [
      "slide24_img2.png",
      "slide24_img3.png"
    ],
    "slide": 24,
    "name": "慢性肝淤血"
  },
  {
    "id": 17,
    "session": "实习三",
    "images": [
      "slide25_img2.png"
    ],
    "slide": 25,
    "name": "瘤细胞栓塞"
  },
  {
    "id": 18,
    "session": "实习五",
    "images": [
      "slide26_img1.jpg"
    ],
    "slide": 26,
    "name": "纤维蛋白性心包炎/绒毛心"
  },
  {
    "id": 19,
    "session": "实习五",
    "images": [
      "slide27_img1.jpg"
    ],
    "slide": 27,
    "name": "急性化脓性阑尾炎"
  },
  {
    "id": 20,
    "session": "实习五",
    "images": [
      "slide28_img2.jpg"
    ],
    "slide": 28,
    "name": "纤维蛋白性心包炎"
  },
  {
    "id": 21,
    "session": "实习五",
    "images": [
      "slide29_img0.png",
      "slide29_img3.png",
      "slide29_img4.png"
    ],
    "slide": 29,
    "name": "急性化脓性阑尾炎"
  },
  {
    "id": 22,
    "session": "实习五",
    "images": [
      "slide30_img2.png",
      "slide30_img3.jpg"
    ],
    "slide": 30,
    "name": "异物肉芽肿"
  },
  {
    "id": 23,
    "session": "实习五",
    "images": [
      "slide44_img2.jpg",
      "slide44_img3.png",
      "slide44_img4.png"
    ],
    "slide": 44,
    "name": "皮肤乳头状瘤"
  },
  {
    "id": 24,
    "session": "实习六",
    "images": [
      "slide31_img1.jpg"
    ],
    "slide": 31,
    "name": "皮肤乳头状瘤"
  },
  {
    "id": 25,
    "session": "实习六",
    "images": [
      "slide32_img2.jpg"
    ],
    "slide": 32,
    "name": "宫颈鳞状细胞癌"
  },
  {
    "id": 26,
    "session": "实习六",
    "images": [
      "slide33_img2.jpg"
    ],
    "slide": 33,
    "name": "食管鳞状细胞癌"
  },
  {
    "id": 27,
    "session": "实习六",
    "images": [
      "slide34_img2.jpg",
      "slide34_img3.jpg"
    ],
    "slide": 34,
    "name": "肠腺癌"
  },
  {
    "id": 28,
    "session": "实习六",
    "images": [
      "slide35_img2.jpg",
      "slide35_img3.jpg"
    ],
    "slide": 35,
    "name": "乳腺癌"
  },
  {
    "id": 29,
    "session": "实习六",
    "images": [
      "slide36_img2.jpg"
    ],
    "slide": 36,
    "name": "肺癌"
  },
  {
    "id": 30,
    "session": "实习六",
    "images": [
      "slide37_img2.jpg"
    ],
    "slide": 37,
    "name": "肝癌"
  },
  {
    "id": 31,
    "session": "实习六",
    "images": [
      "slide38_img2.jpg",
      "slide38_img3.jpg"
    ],
    "slide": 38,
    "name": "骨肉瘤"
  },
  {
    "id": 32,
    "session": "实习六",
    "images": [
      "slide39_img2.jpg"
    ],
    "slide": 39,
    "name": "脂肪瘤"
  },
  {
    "id": 33,
    "session": "实习六",
    "images": [
      "slide40_img2.jpg"
    ],
    "slide": 40,
    "name": "子宫平滑肌瘤"
  },
  {
    "id": 34,
    "session": "实习六",
    "images": [
      "slide41_img2.jpg"
    ],
    "slide": 41,
    "name": "乳腺纤维腺瘤"
  },
  {
    "id": 35,
    "session": "实习六",
    "images": [
      "slide42_img2.png",
      "slide42_img3.jpg"
    ],
    "slide": 42,
    "name": "鳞状细胞癌"
  },
  {
    "id": 36,
    "session": "实习六",
    "images": [
      "slide43_img2.jpg",
      "slide43_img3.jpg"
    ],
    "slide": 43,
    "name": "腺癌"
  },
  {
    "id": 37,
    "session": "实习六",
    "images": [
      "slide45_img2.jpg",
      "slide45_img3.jpg"
    ],
    "slide": 45,
    "name": "淋巴结转移性癌"
  },
  {
    "id": 38,
    "session": "实习九",
    "images": [
      "slide46_img2.jpg"
    ],
    "slide": 46,
    "name": "动脉粥样硬化"
  },
  {
    "id": 39,
    "session": "实习九",
    "images": [
      "slide47_img2.jpg",
      "slide47_img3.jpg"
    ],
    "slide": 47,
    "name": "颗粒性固缩肾"
  },
  {
    "id": 40,
    "session": "实习九",
    "images": [
      "slide48_img2.jpg"
    ],
    "slide": 48,
    "name": "动脉粥样硬化"
  },
  {
    "id": 41,
    "session": "实习九",
    "images": [
      "slide49_img2.png",
      "slide49_img3.jpg"
    ],
    "slide": 49,
    "name": "动脉粥样硬化"
  },
  {
    "id": 42,
    "session": "实习十",
    "images": [
      "slide50_img2.jpg",
      "slide50_img3.jpg"
    ],
    "slide": 50,
    "name": "风湿性心脏病"
  },
  {
    "id": 43,
    "session": "实习十",
    "images": [
      "slide51_img2.png"
    ],
    "slide": 51,
    "name": "病毒性心肌炎"
  },
  {
    "id": 44,
    "session": "实习十一",
    "images": [
      "slide52_img2.jpg"
    ],
    "slide": 52,
    "name": "大叶性肺炎"
  },
  {
    "id": 45,
    "session": "实习十一",
    "images": [
      "slide53_img2.jpg"
    ],
    "slide": 53,
    "name": "小叶性肺炎"
  },
  {
    "id": 46,
    "session": "实习十一",
    "images": [
      "slide54_img2.png",
      "slide54_img3.jpg"
    ],
    "slide": 54,
    "name": "大叶性肺炎"
  },
  {
    "id": 47,
    "session": "实习十一",
    "images": [
      "slide55_img2.png",
      "slide55_img3.png"
    ],
    "slide": 55,
    "name": "小叶性肺炎"
  },
  {
    "id": 48,
    "session": "实习十二",
    "images": [
      "slide56_img2.jpg",
      "slide56_img3.jpg"
    ],
    "slide": 56,
    "note": "VS胃溃疡",
    "name": "胃癌"
  },
  {
    "id": 49,
    "session": "实习十二",
    "images": [
      "slide57_img2.jpg"
    ],
    "slide": 57,
    "name": "良性溃疡"
  },
  {
    "id": 50,
    "session": "实习十三",
    "images": [
      "slide58_img2.jpg"
    ],
    "slide": 58,
    "name": "肝硬化"
  },
  {
    "id": 51,
    "session": "实习十三",
    "images": [
      "slide59_img2.jpg"
    ],
    "slide": 59,
    "name": "肝硬化"
  },
  {
    "id": 52,
    "session": "实习十三",
    "images": [
      "slide60_img2.png",
      "slide60_img3.jpg"
    ],
    "slide": 60,
    "name": "肝癌"
  },
  {
    "id": 53,
    "session": "实习十四",
    "images": [
      "slide61_img2.jpg"
    ],
    "slide": 61,
    "name": "瘢痕性固缩肾/慢性肾盂肾炎"
  },
  {
    "id": 54,
    "session": "实习十四",
    "images": [
      "slide62_img2.jpg"
    ],
    "slide": 62,
    "name": "急进性肾小球肾炎"
  },
  {
    "id": 55,
    "session": "实习十四",
    "images": [
      "slide63_img2.jpg"
    ],
    "slide": 63,
    "name": "肾透明细胞性肾细胞癌"
  },
  {
    "id": 56,
    "session": "实习十五",
    "images": [
      "slide64_img2.jpg"
    ],
    "slide": 64,
    "name": "结节性甲状腺肿"
  },
  {
    "id": 57,
    "session": "实习十五",
    "images": [
      "slide65_img2.jpg"
    ],
    "slide": 65,
    "name": "甲状腺乳头状癌"
  },
  {
    "id": 58,
    "session": "实习十五",
    "images": [
      "slide66_img2.png",
      "slide66_img3.jpg"
    ],
    "slide": 66,
    "name": "甲状腺乳头状癌"
  },
  {
    "id": 59,
    "session": "实习十六",
    "images": [
      "slide67_img2.jpg",
      "slide67_img3.jpg"
    ],
    "slide": 67,
    "name": "肺结核"
  },
  {
    "id": 60,
    "session": "实习十六",
    "images": [
      "slide68_img2.jpg"
    ],
    "slide": 68,
    "name": "肺结核"
  },
  {
    "id": 61,
    "session": "实习十七",
    "images": [
      "slide69_img2.jpg",
      "slide69_img3.jpg"
    ],
    "slide": 69,
    "name": "伤寒"
  },
  {
    "id": 62,
    "session": "实习十七",
    "images": [
      "slide70_img2.jpg",
      "slide70_img3.jpg"
    ],
    "slide": 70,
    "name": "血吸虫"
  },
  {
    "id": 63,
    "session": "实习十八",
    "images": [
      "slide71_img2.jpg",
      "slide71_img3.jpg"
    ],
    "slide": 71,
    "name": "流行性脑脊髓膜炎"
  },
  {
    "id": 64,
    "session": "实习十八",
    "images": [
      "slide72_img2.png",
      "slide72_img3.jpg"
    ],
    "slide": 72,
    "name": "流行性乙型脑炎"
  }
];