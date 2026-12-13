// 《圈子圈套》三部曲 · 虚构商战世界的 C4 隐喻建模
// 说明：这不是软件架构，而是把小说世界按 C4 语法映射为可读的"系统"——
//   person = 人物；softwareSystem = 公司/客户；关系 = 任职/对决/代理/情感。
// 证据：王强《圈子圈套》三部曲（2005—2007）及公开出版资料；未采用影视改编剧情。

workspace "圈子圈套" "外企商战三部曲的虚构世界架构（C4 隐喻建模，非真实企业）" {

  model {
    // ── 人物（Actors） ──
    hongjun   = person "洪钧" "主人公 · 销售出身；ICE 代理首席代表 → 维西尔中国区总经理"
    yuwei     = person "俞威" "夙敌 · 科曼销售总监 → 跳槽 ICE 任中国区总经理"
    linda     = person "琳达" "ICE 市场总监 · 洪钧旧情，后转投俞威"
    feibi     = person "菲比" "维西尔销售经理 · 洪钧恋人"
    dengwen   = person "邓汶" "海归 · 洪钧大学舍友；ICE 研发中心负责人、被构陷的'定时炸弹'"
    luojie    = person "罗杰" "维西尔高管 · 引洪钧入局"
    xiaoxue   = person "小薛" "维西尔销售新人 · 死磕陆翔拿下大单"
    laola     = person "劳拉" "维西尔亚太区 · 支持洪钧"
    weien     = person "韦恩" "维西尔总部高层 · 审查施压"
    fanyuzhou = person "范宇宙" "代理商 · 同时持三家投标，普发扫黄局设局人"

    // ── 公司（Systems） ──
    ice = softwareSystem "ICE" "美资软件巨头；合智局后俞威掌权" {
      tags "Vendor"
    }
    virs = softwareSystem "维西尔" "同场竞品；洪钧的主场" {
      tags "Vendor"
    }
    corman = softwareSystem "科曼" "俞威发迹地" {
      tags "Vendor"
    }

    // ── 客户（External systems） ──
    hezhi = softwareSystem "合智集团" "战局篇开局之单 · 俞威偷单" {
      tags "Client"
    }
    pufa = softwareSystem "普发" "战局篇翻盘之单 · 柳总摇摆 · 洪钧夺单" {
      tags "Client"
    }
    first = softwareSystem "中国第一资源集团" "终局篇超级大单 · 关键证据翻盘" {
      tags "Client"
    }

    // ── 关系（Relationships） ──
    hongjun -> ice    "曾任 · 中国区代理首席代表"
    hongjun -> virs   "任职 · 中国区总经理"
    yuwei   -> corman "曾任 · 销售总监"
    yuwei   -> ice    "任职 · 中国区总经理（跳槽夺位）"
    hongjun -> yuwei  "商战对决 · 合智 / 普发 / 第一资源"
    hongjun -> feibi  "恋人"
    hongjun -> linda  "旧情"
    linda   -> yuwei  "转向合作"
    yuwei   -> dengwen "利用与构陷"
    dengwen -> ice    "任职 · 研发中心负责人"
    dengwen -> hongjun "老同学 · 反目与和解"
    laola   -> hongjun "支持 · 背书"
    weien   -> hongjun "审查 · 施压"
    fanyuzhou -> ice    "代理投标"
    fanyuzhou -> virs   "代理投标"
    fanyuzhou -> corman "代理投标"
    hongjun -> hezhi  "参与竞标（失单）"
    hongjun -> pufa   "竞价夺单（胜）"
    hongjun -> first  "终局决战（胜）"
    yuwei   -> first  "终局对决（败）"
  }

  views {
    systemLandscape "landscape" "系统景观 · 三家外企 × 客户战场 × 代理商" {
      include *
      autolayout tb
    }

    systemContext virs "维西尔上下文 · 洪钧的主场" {
      include *
      autolayout tb
    }
  }
}