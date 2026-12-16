const ENUM_LABELS = {
  en: {
    sensor: {
      pcs_status: { normal: "Normal", sleep: "Sleep", fault: "Fault" },
      grid_status: { on_grid: "On grid", off_grid: "Off grid" },
      eps: { off: "Off", on: "On" },
      system_status: {
        parallel: "Parallel",
        modbus: "Third-party Modbus",
        init: "Initializing",
        selfcheck: "Self check",
        gencheck: "Generator check",
        generator: "Generator running",
        panel: "Control panel schedule",
        ems: "Local EMS",
      },
      parallel_role: { single: "Single", master: "Master", slave: "Slave" },
      generator_grid_source: {
        detecting: "Detecting",
        non_generator: "Non-generator source",
        generator: "Generator",
      },
    },
    select: {
      work_mode: {
        ai: "AI",
        self_consumption: "Self consumption",
        time_of_use: "Time of use",
        backup: "Backup",
      },
      ai_offline: {
        self_consumption: "Self consumption",
        remote_shutdown: "Remote shutdown",
      },
    },
  },
  zh: {
    sensor: {
      pcs_status: { normal: "正常", sleep: "休眠", fault: "故障" },
      grid_status: { on_grid: "并网", off_grid: "离网" },
      eps: { off: "关", on: "开" },
      system_status: {
        parallel: "并机控制",
        modbus: "第三方 Modbus",
        init: "初始化",
        selfcheck: "自检",
        gencheck: "发电机检测",
        generator: "发电机运行",
        panel: "面板分时策略",
        ems: "本地 EMS",
      },
      parallel_role: { single: "单机", master: "主机", slave: "从机" },
      generator_grid_source: {
        detecting: "检测中",
        non_generator: "非发电机电源",
        generator: "发电机",
      },
    },
    select: {
      work_mode: {
        ai: "AI 模式",
        self_consumption: "自发自用",
        time_of_use: "分时模式",
        backup: "备电模式",
      },
      ai_offline: {
        self_consumption: "离线后自发自用",
        remote_shutdown: "远程关机",
      },
    },
  },
};

const I18N = {
  en: {
    loading: "Loading APS HouseStorage…",
    loadFailed: "Unable to load APS HouseStorage",
    emptyTitle: "No APS HouseStorage device is configured.",
    emptyHint: "Add the integration in Settings → Devices & services.",
    retry: "Retry",
    online: "Online",
    offline: "Offline",
    unavailable: "Unavailable",
    on: "On",
    off: "Off",
    enabled: "Enabled",
    disabled: "Disabled",
    configured: "configured",
    noActiveAlarms: "No active alarms",
    alarmActive: (n) => `${n} active`,
    singleDevice: "Single HA device",
    firmware: "Firmware",
    hardware: "Hardware",
    serial: "Serial",
    device: "Device",
    controls: "Controls",
    controlsHint: (n) => `${n} module cards · common controls`,
    realtime: "Real-time data",
    realtimeHint: "Key metrics first, details collapsed",
    energy: "Energy totals",
    energyHint: "12 lifetime totals · compact grid",
    diagnostics: "Diagnostics & advanced",
    diagnosticsHint: "Low-frequency details collapsed by default",
    detailsSummary: (n) => `Battery, electrical & control details · ${n} more entities`,
    itemCount: (n) => `${n} controls`,
    entityCount: (n) => `${n} entities`,
    actionFailed: "Action failed",
    modules: {
      energy_strategy: "Energy strategy",
      grid_current_limit: "Grid current limit",
      zero_export: "Zero export",
      peak_shaving: "Peak shaving",
      tou_schedule: "Time-of-use schedule",
    },
    tou: {
      hint: "Edit time groups and slots here. Saving replaces the complete device schedule.",
      groupsCount: (n) => `${n} group${n === 1 ? "" : "s"}`,
      noGroups: "No time-of-use groups configured.",
      groupLabel: (n) => `Group ${n}`,
      noSlots: "No time slots in this group.",
      weekdaysLabel: "Weekdays",
      weekdays: ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
      enabled: "Enabled",
      addGroup: "Add group",
      removeGroup: "Remove group",
      addSlot: "Add slot",
      removeSlot: "Remove slot",
      start: "Start",
      end: "End",
      mode: "Action",
      modes: { charge: "Charge", discharge: "Discharge", self_use: "Self use" },
      power: "Power",
      gridCharge: "Allow grid charge",
      gridDischarge: "Allow grid discharge",
      save: "Save schedule",
      saving: "Saving…",
      clear: "Clear",
      modeHint: "Time-of-use mode is active. Configure time slots and charge/discharge parameters in the schedule card below.",
      open: "Open schedule",
    },
    diag: {
      system_init: {
        title: "System status & initialization",
        desc: "Control source · Init status · Init step",
      },
      meter: {
        title: "Meter",
        desc: "Grid / PV / Generator type & online",
      },
      ems: {
        title: "EMS",
        desc: "Mode · Set power · Charge / discharge limits",
      },
      parallel: {
        title: "Parallel",
        desc: "Role · Device count",
      },
      modbus_generator: {
        title: "Modbus & generator details",
        desc: "Address · Method · Baud · Power · RS485/LAN · Generator source/work status",
      },
      control_panel: {
        title: "Control panel & schedules",
        desc: "Panel index/schedule · TOU · AI offline behavior",
      },
      alarms: {
        title: "Alarms",
        desc: "14 aggregated alarms",
      },
      raw_alarm_words: {
        title: "Raw alarm words",
        desc: "Disabled by default · diagnostics only",
      },
    },
  },
  zh: {
    loading: "正在加载 APS HouseStorage…",
    loadFailed: "无法加载 APS HouseStorage",
    emptyTitle: "尚未配置 APS HouseStorage 设备。",
    emptyHint: "请在 设置 → 设备与服务 中添加集成。",
    retry: "重试",
    online: "在线",
    offline: "离线",
    unavailable: "不可用",
    on: "开",
    off: "关",
    enabled: "已启用",
    disabled: "未启用",
    configured: "组",
    noActiveAlarms: "无活动告警",
    alarmActive: (n) => `${n} 项活动`,
    singleDevice: "单个 HA 设备",
    firmware: "固件",
    hardware: "硬件",
    serial: "序列号",
    device: "设备",
    controls: "控制",
    controlsHint: (n) => `${n} 个功能框 · 常用控制`,
    realtime: "实时数据",
    realtimeHint: "核心指标置顶，其余折叠",
    energy: "电量统计",
    energyHint: "12 项累计电量 · 紧凑网格",
    diagnostics: "诊断与高级",
    diagnosticsHint: "低频信息默认收起，不占据主界面",
    detailsSummary: (n) => `电池、电气与控制细节 · 其余 ${n} 项`,
    itemCount: (n) => `${n} 项`,
    entityCount: (n) => `${n} 个实体`,
    actionFailed: "操作失败",
    modules: {
      energy_strategy: "能量策略",
      grid_current_limit: "并网限流",
      zero_export: "零功率导出",
      peak_shaving: "削峰填谷",
      tou_schedule: "分时策略",
    },
    tou: {
      hint: "在此编辑分时组、时间段与充放电参数。保存时会整体替换设备上的全部分时策略。",
      groupsCount: (n) => `${n} 组`,
      noGroups: "尚未配置分时组。",
      groupLabel: (n) => `分组 ${n}`,
      noSlots: "该分组暂无时段。",
      weekdaysLabel: "生效星期",
      weekdays: ["周一", "周二", "周三", "周四", "周五", "周六", "周日"],
      enabled: "启用",
      addGroup: "添加分组",
      removeGroup: "删除分组",
      addSlot: "添加时段",
      removeSlot: "删除时段",
      start: "开始",
      end: "结束",
      mode: "动作",
      modes: { charge: "充电", discharge: "放电", self_use: "自发自用" },
      power: "功率",
      gridCharge: "允许电网充电",
      gridDischarge: "允许向电网放电",
      save: "保存策略",
      saving: "保存中…",
      clear: "清空",
      modeHint: "当前已选择分时模式，请在下方“分时策略”中配置时间段与充放电参数。",
      open: "去配置",
    },
    diag: {
      system_init: {
        title: "系统状态与初始化",
        desc: "控制源 · 初始化状态 · 初始化步骤",
      },
      meter: {
        title: "电表",
        desc: "电网 / 光伏 / 发电机类型与在线状态",
      },
      ems: {
        title: "EMS",
        desc: "模式 · 设定功率 · 充放电限值",
      },
      parallel: {
        title: "并机",
        desc: "角色 · 设备数量",
      },
      modbus_generator: {
        title: "Modbus 与发电机详情",
        desc: "地址 · 方式 · 波特率 · 功率 · RS485/LAN · 发电机电源类型/工作状态",
      },
      control_panel: {
        title: "控制面板与策略",
        desc: "面板索引/策略 · 分时策略 · AI 离线行为",
      },
      alarms: {
        title: "告警",
        desc: "14 项聚合告警",
      },
      raw_alarm_words: {
        title: "原始告警字",
        desc: "默认禁用 · 仅诊断",
      },
    },
  },
};

const STYLES = `
:host {
  color-scheme: light dark;
  --page-bg: var(--primary-background-color, light-dark(#f2f5f9, #0f1115));
  --surface: var(--card-background-color, var(--ha-card-background, light-dark(#ffffff, #1b1e24)));
  --surface-2: var(--secondary-background-color, light-dark(#f7f8fa, #232730));
  --text: var(--primary-text-color, light-dark(#1f2328, #e6e8ec));
  --muted: var(--secondary-text-color, light-dark(#68707c, #9da4b0));
  --border: var(--divider-color, light-dark(#e3e6eb, #2d323c));
  --accent: var(--primary-color, light-dark(#03a9f4, #4fc3f7));
  --ok: var(--success-color, light-dark(#2e7d32, #66bb6a));
  --ok-bg: light-dark(rgba(46, 125, 50, .10), rgba(102, 187, 106, .16));
  --danger: var(--error-color, light-dark(#c62828, #ef5350));
  --danger-bg: light-dark(rgba(198, 40, 40, .08), rgba(239, 83, 80, .15));
  --warn: var(--warning-color, light-dark(#ef6c00, #ffb74d));
  --shadow: var(--ha-card-box-shadow, 0 1px 2px light-dark(rgba(20, 30, 50, .08), rgba(0, 0, 0, .4)));
  --radius: var(--ha-card-border-radius, 12px);
  display: block;
  min-height: 100%;
  background: var(--page-bg);
  color: var(--text);
  font-family: var(--ha-font-family-body, var(--paper-font-body1_-_font-family, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "PingFang SC", "Microsoft YaHei", sans-serif));
  font-size: 13px;
  line-height: 1.45;
}
*, *::before, *::after { box-sizing: border-box; }
[hidden] { display: none !important; }
button, input, select { font: inherit; color: inherit; }
button { -webkit-tap-highlight-color: transparent; }
.page {
  max-width: 1180px;
  margin: 0 auto;
  padding: 16px 20px 36px;
}
.crumb {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px;
  color: var(--muted);
  font-size: 12px;
  margin: 0 2px 12px;
}
.crumb .sep { opacity: .55; }
.crumb strong { color: var(--text); font-weight: 500; }
.entry-picker {
  margin-left: auto;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 12px;
  color: var(--muted);
}
.entry-picker select {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 4px 8px;
  min-height: 30px;
  color: var(--text);
}
.device-header {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 12px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 14px 16px;
  box-shadow: var(--shadow);
  margin-bottom: 12px;
}
.device-badge {
  width: 44px;
  height: 44px;
  border-radius: 12px;
  display: grid;
  place-items: center;
  background: linear-gradient(145deg, #039be5, #01579b);
  color: #fff;
  font-weight: 600;
  font-size: 12px;
  letter-spacing: .03em;
  flex: 0 0 auto;
}
.device-heading { flex: 1 1 180px; min-width: 160px; }
.device-title { font-size: 17px; font-weight: 500; line-height: 1.25; }
.device-sub { color: var(--muted); font-size: 12px; margin-top: 2px; }
.meta-chips {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  width: 100%;
  padding-top: 2px;
}
.chip {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 3px 8px;
  border-radius: 999px;
  background: var(--surface-2);
  border: 1px solid var(--border);
  color: var(--muted);
  font-size: 11.5px;
  white-space: nowrap;
  max-width: 100%;
}
.chip.ok { color: var(--ok); background: var(--ok-bg); border-color: transparent; }
.chip.offline { color: var(--danger); background: var(--danger-bg); border-color: transparent; }
.dot { width: 6px; height: 6px; border-radius: 50%; background: currentColor; flex: 0 0 auto; }
.status-strip {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(130px, 1fr));
  gap: 8px;
  margin-bottom: 14px;
}
.status-pill {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 9px 11px;
  box-shadow: var(--shadow);
  min-width: 0;
}
.status-pill .label { color: var(--muted); font-size: 11px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.status-pill .value {
  font-weight: 500;
  margin-top: 2px;
  font-size: 13px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.banner {
  border-radius: 10px;
  padding: 9px 12px;
  margin-bottom: 12px;
  font-size: 12px;
  overflow-wrap: anywhere;
}
.banner.error {
  background: var(--danger-bg);
  border: 1px solid light-dark(rgba(198, 40, 40, .25), rgba(239, 83, 80, .35));
  color: var(--danger);
}
.section-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 8px;
  margin: 16px 2px 8px;
  font-size: 14px;
  font-weight: 500;
}
.section-head .hint { color: var(--muted); font-size: 11.5px; font-weight: 400; text-align: right; }
.module-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px;
}
.module-card, .flat-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  box-shadow: var(--shadow);
  padding: 12px;
  min-width: 0;
}
.module-card { display: flex; flex-direction: column; gap: 9px; }
.module-title {
  display: flex;
  align-items: center;
  gap: 7px;
  font-weight: 500;
  font-size: 13px;
  margin-bottom: 1px;
}
.module-mark { width: 8px; height: 8px; border-radius: 3px; background: var(--accent); flex: 0 0 auto; }
.module-title .count { margin-left: auto; color: var(--muted); font-weight: 400; font-size: 11px; white-space: nowrap; }
.field-row, .toggle-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  min-height: 34px;
}
.field-row .name, .toggle-row .name {
  color: var(--muted);
  font-size: 12px;
  min-width: 0;
  overflow: hidden;
  text-overflow: ellipsis;
}
.value-chip {
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: 999px;
  padding: 4px 9px;
  font-size: 11.5px;
  color: var(--muted);
  white-space: nowrap;
  max-width: 60%;
  overflow: hidden;
  text-overflow: ellipsis;
}
.select-input {
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 6px 8px;
  min-height: 34px;
  min-width: 132px;
  max-width: 65%;
  color: var(--text);
  font-size: 12.5px;
  cursor: pointer;
}
.select-input:disabled, .number-input:disabled, .toggle:disabled { opacity: .55; cursor: not-allowed; }
.num-input {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 0 8px;
  min-height: 34px;
  min-width: 82px;
}
.number-input {
  width: 66px;
  min-width: 0;
  border: 0;
  outline: 0;
  background: transparent;
  padding: 5px 0;
  text-align: right;
  font-variant-numeric: tabular-nums;
  font-size: 12.5px;
}
.number-input::-webkit-outer-spin-button,
.number-input::-webkit-inner-spin-button { -webkit-appearance: none; margin: 0; }
.number-input { -moz-appearance: textfield; appearance: textfield; }
.num-input:focus-within { outline: 2px solid var(--accent); outline-offset: 1px; }
.num-input .unit { color: var(--muted); font-size: 11px; flex: 0 0 auto; }
.toggle {
  width: 34px;
  height: 20px;
  border-radius: 999px;
  background: light-dark(#cfd5de, #3a404b);
  border: 0;
  padding: 0;
  position: relative;
  flex: 0 0 auto;
  cursor: pointer;
}
.toggle::after {
  content: "";
  position: absolute;
  top: 2px;
  left: 2px;
  width: 16px;
  height: 16px;
  border-radius: 50%;
  background: #fff;
  box-shadow: 0 1px 2px rgba(0, 0, 0, .22);
  transition: left .12s ease;
}
.toggle.on { background: var(--accent); }
.toggle.on::after { left: 16px; }
.toggle.busy { opacity: .65; cursor: wait; }
button:focus-visible, select:focus-visible {
  outline: 2px solid var(--accent);
  outline-offset: 2px;
}
.mini-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 7px;
}
.mini-field {
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: 9px;
  padding: 7px 8px;
  min-width: 0;
}
.mini-field .m-label { color: var(--muted); font-size: 10.5px; line-height: 1.25; min-height: 26px; }
.mini-field .num-input {
  width: 100%;
  min-width: 0;
  background: transparent;
  border: 0;
  padding: 0;
  min-height: 26px;
  gap: 3px;
}
.mini-field .number-input { width: 100%; text-align: left; font-size: 14px; font-weight: 500; padding: 2px 0; }
.mini-field .mini-value { display: flex; align-items: center; min-height: 26px; font-size: 14px; font-weight: 500; font-variant-numeric: tabular-nums; }
.shadow-none { box-shadow: none; }
.inline-pair {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  align-items: stretch;
}
.inline-cell {
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: 9px;
  padding: 8px 9px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  min-width: 0;
}
.inline-cell .name { color: var(--muted); font-size: 11px; }
.inline-cell .inline-body {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 6px;
  min-height: 32px;
}
.inline-cell .pair-status { color: var(--muted); font-size: 11px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.inline-cell .num-input {
  width: 100%;
  min-width: 0;
  background: transparent;
  border: 0;
  padding: 0;
  min-height: 30px;
  justify-content: space-between;
}
.inline-cell .number-input { width: 100%; text-align: left; font-size: 16px; font-weight: 500; padding: 2px 0; }
.metric-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 8px;
}
.metric {
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 9px 10px;
  min-width: 0;
}
.metric .m-label { color: var(--muted); font-size: 11px; line-height: 1.25; min-height: 28px; overflow: hidden; }
.metric .m-value {
  font-size: 16px;
  font-weight: 500;
  font-variant-numeric: tabular-nums;
  margin-top: 3px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.m-value .m-unit { font-size: 11px; font-weight: 400; color: var(--muted); margin-left: 3px; }
details { margin-top: 10px; border-top: 1px solid var(--border); padding-top: 9px; }
summary {
  cursor: pointer;
  color: var(--muted);
  font-size: 12px;
  list-style: none;
  display: flex;
  align-items: center;
  gap: 6px;
  min-height: 30px;
  user-select: none;
}
summary::-webkit-details-marker { display: none; }
summary::before { content: "▸"; font-size: 11px; color: var(--muted); flex: 0 0 auto; }
details[open] > summary::before { content: "▾"; }
.detail-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 6px 10px;
  margin-top: 8px;
  padding: 9px 10px;
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: 9px;
}
.detail-line { display: flex; justify-content: space-between; gap: 8px; font-size: 11.5px; min-width: 0; }
.detail-line .d-name { color: var(--muted); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.detail-line .d-val { font-variant-numeric: tabular-nums; white-space: nowrap; }
.energy-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 8px;
}
.energy-item {
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: 9px;
  padding: 8px 9px;
  display: flex;
  flex-direction: column;
  gap: 3px;
  min-width: 0;
}
.energy-item .e-label { color: var(--muted); font-size: 11px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.energy-item .e-value {
  font-size: 13.5px;
  font-weight: 500;
  font-variant-numeric: tabular-nums;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.diag-list { display: flex; flex-direction: column; }
.diag-group { margin-top: 0; border-top: 0; border-bottom: 1px solid var(--border); padding: 0; }
.diag-group:last-child { border-bottom: 0; }
.diag-summary { min-height: 42px; padding: 6px 2px; gap: 8px; color: var(--muted); }
.diag-summary::before { margin-right: 0; }
.diag-name { min-width: 0; flex: 1 1 auto; }
.diag-name strong { display: block; font-weight: 500; font-size: 12.5px; color: var(--text); }
.diag-name span { display: block; color: var(--muted); font-size: 11px; }
.diag-meta { color: var(--muted); font-size: 11px; white-space: nowrap; flex: 0 0 auto; }
.alarm-summary { display: inline-flex; align-items: center; gap: 6px; flex: 0 0 auto; }
.alarm-count { font-size: 11px; color: var(--ok); white-space: nowrap; }
.alarm-count.alert { color: var(--danger); font-weight: 500; }
.alarm-dots { display: inline-flex; gap: 3px; flex-wrap: wrap; justify-content: flex-end; max-width: 110px; }
.alarm-dots i { width: 6px; height: 6px; border-radius: 50%; background: light-dark(#b9e4c0, #2e5c35); display: block; }
.alarm-dots i.on { background: var(--danger); }
.alarm-dots i.unavailable { background: var(--muted); opacity: .45; }
.diag-content { padding: 0 0 8px 16px; }
.diag-content .detail-grid { margin-top: 0; }
.module-card.tou-card { grid-column: 1 / -1; }
.tou-editor { display: flex; flex-direction: column; gap: 9px; }
.tou-hint { color: var(--muted); font-size: 11.5px; }
.tou-callout {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  padding: 8px 10px;
  border: 1px solid var(--accent);
  border-radius: 8px;
  background: var(--surface-2);
  color: var(--text);
  font-size: 11.5px;
}
.tou-callout[hidden] { display: none; }
.tou-callout span { min-width: 0; }
.tou-group {
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 10px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.tou-group-head { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
.tou-check { display: inline-flex; align-items: center; gap: 6px; font-weight: 500; font-size: 12.5px; cursor: pointer; }
.tou-row { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
.tou-row-label { color: var(--muted); font-size: 11.5px; min-width: 56px; }
.tou-days { display: flex; flex-wrap: wrap; gap: 5px; }
.tou-day {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 3px 7px;
  border: 1px solid var(--border);
  border-radius: 999px;
  background: var(--surface);
  font-size: 11.5px;
  color: var(--muted);
  cursor: pointer;
  user-select: none;
}
.tou-day.on { color: var(--text); border-color: var(--accent); }
.tou-day input, .tou-flag input, .tou-check input { margin: 0; accent-color: var(--accent); }
.tou-slots { display: flex; flex-direction: column; gap: 6px; }
.tou-slot { background: var(--surface); border: 1px solid var(--border); border-radius: 9px; padding: 7px 8px; }
.tou-slot-main { display: flex; flex-wrap: wrap; align-items: center; gap: 7px; }
.tou-inline { display: inline-flex; align-items: center; gap: 4px; color: var(--muted); font-size: 11px; white-space: nowrap; }
.tou-input {
  background: var(--surface-2);
  border: 1px solid var(--border);
  border-radius: 7px;
  padding: 4px 6px;
  min-height: 30px;
  color: var(--text);
  font-size: 12px;
}
.tou-time { width: 58px; text-align: center; font-variant-numeric: tabular-nums; }
.tou-power { width: 78px; text-align: right; font-variant-numeric: tabular-nums; }
.tou-mode { min-height: 30px; max-width: 120px; }
.tou-input:focus-visible { outline: 2px solid var(--accent); outline-offset: 1px; }
.tou-input:disabled { opacity: .55; }
.tou-arrow { color: var(--muted); font-size: 11px; }
.tou-flag { display: inline-flex; align-items: center; gap: 4px; color: var(--muted); font-size: 11.5px; cursor: pointer; user-select: none; white-space: nowrap; }
.tou-icon-btn {
  border: 1px solid var(--border);
  background: var(--surface-2);
  color: var(--muted);
  border-radius: 7px;
  width: 28px;
  height: 28px;
  min-height: 28px;
  display: inline-grid;
  place-items: center;
  cursor: pointer;
  padding: 0;
  line-height: 1;
}
.tou-icon-btn:hover:not(:disabled) { color: var(--danger); border-color: var(--danger); }
.tou-icon-btn:disabled, .tou-btn:disabled { opacity: .5; cursor: not-allowed; }
.tou-actions { display: flex; flex-wrap: wrap; align-items: center; gap: 7px; }
.tou-spacer { flex: 1 1 auto; }
.tou-btn {
  border: 1px solid var(--border);
  background: var(--surface-2);
  color: var(--text);
  border-radius: 8px;
  padding: 6px 11px;
  min-height: 32px;
  font-size: 12px;
  cursor: pointer;
}
.tou-btn:hover:not(:disabled) { border-color: var(--accent); }
.tou-btn.primary { background: var(--accent); border-color: transparent; color: #fff; font-weight: 500; }
.tou-btn.danger { color: var(--danger); }
.tou-empty, .tou-empty-slot {
  color: var(--muted);
  font-size: 12px;
  padding: 8px;
  text-align: center;
  border: 1px dashed var(--border);
  border-radius: 8px;
}
.center-card {
  max-width: 520px;
  margin: 60px auto;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  box-shadow: var(--shadow);
  padding: 24px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  text-align: center;
  color: var(--muted);
}
.center-card .error-title { color: var(--text); font-weight: 500; font-size: 14px; }
.center-card .error-message { font-size: 12px; overflow-wrap: anywhere; }
.spinner {
  width: 22px;
  height: 22px;
  border-radius: 50%;
  border: 2px solid var(--border);
  border-top-color: var(--accent);
  animation: spin .8s linear infinite;
}
@keyframes spin { to { transform: rotate(360deg); } }
.retry-btn {
  border: 1px solid var(--border);
  background: var(--surface-2);
  border-radius: 8px;
  padding: 7px 14px;
  min-height: 34px;
  cursor: pointer;
  color: var(--text);
}
.retry-btn:hover { border-color: var(--accent); }
@media (prefers-reduced-motion: reduce) {
  .spinner { animation: none; }
  .toggle::after { transition: none; }
}
@media (max-width: 900px) {
  .metric-grid, .energy-grid, .detail-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 640px) {
  .page { padding: 12px 12px 28px; }
  .module-grid { grid-template-columns: 1fr; }
  .mini-grid { grid-template-columns: 1fr 1fr; }
  .metric-grid, .energy-grid { grid-template-columns: 1fr 1fr; }
  .detail-grid { grid-template-columns: 1fr; }
  .section-head { flex-wrap: wrap; }
  .section-head .hint { text-align: left; }
  .device-header { padding: 12px; }
}
@media (max-width: 360px) {
  .metric-grid, .energy-grid, .mini-grid { grid-template-columns: 1fr; }
  .inline-pair { grid-template-columns: 1fr; }
}
`;

const clampText = (value) => (value === undefined || value === null ? "" : String(value));

function escapeHtml(value) {
  return clampText(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function splitFieldId(value) {
  const text = clampText(value);
  const index = text.indexOf(":");
  if (index === -1) return ["", text];
  return [text.slice(0, index), text.slice(index + 1)];
}

class ApsHouseStoragePanel extends HTMLElement {
  constructor() {
    super();
    this.attachShadow({ mode: "open" });
    this.shadowRoot.innerHTML = `<style>${STYLES}</style><div class="page"></div>`;
    this._root = this.shadowRoot.querySelector(".page");
    this._hass = null;
    this._panel = null;
    this._info = null;
    this._infoPromise = null;
    this._entryIndex = 0;
    this._built = false;
    this._loading = false;
    this._updateScheduled = false;
    this._pending = new Set();
    this._actionError = "";
    this._errorTimer = null;
    this._touDraft = null;
    this._touSignature = null;
    this._touDirty = false;
    this._touSaving = false;
    this._root.addEventListener("click", (event) => this._onClick(event));
    this._root.addEventListener("change", (event) => this._onChange(event));
    this._root.addEventListener("input", (event) => this._onInput(event));
    this._root.addEventListener("keydown", (event) => this._onKeydown(event));
  }

  set hass(hass) {
    this._hass = hass;
    if (this.isConnected) this._start();
  }

  get hass() {
    return this._hass;
  }

  set panel(panel) {
    this._panel = panel;
  }

  get panel() {
    return this._panel;
  }

  connectedCallback() {
    if (this._hass) this._start();
  }

  disconnectedCallback() {
    if (this._errorTimer) {
      clearTimeout(this._errorTimer);
      this._errorTimer = null;
    }
  }

  _start() {
    if (!this._hass) return;
    if (!this._info && !this._infoPromise) {
      this._infoPromise = this._loadInfo();
    } else if (this._built) {
      this._scheduleUpdate();
    }
  }

  async _loadInfo() {
    this._loading = true;
    this._loadError = "";
    this._renderLoading();
    try {
      const info = await this._hass.callWS({ type: "aps_housestorage/panel_info" });
      this._info = info;
      if (!info || !Array.isArray(info.entries) || info.entries.length === 0) {
        this._renderEmpty();
        return;
      }
      this._entryIndex = Math.min(this._entryIndex, info.entries.length - 1);
      this._build();
      this._update();
    } catch (err) {
      this._loadError = err && err.message ? err.message : String(err || "Unknown error");
      this._renderError();
    } finally {
      this._loading = false;
      this._infoPromise = null;
    }
  }

  _langKey() {
    const lang = (this._hass && (this._hass.language || (this._hass.locale && this._hass.locale.language))) || "en";
    return String(lang).toLowerCase().startsWith("zh") ? "zh" : "en";
  }

  _t() {
    return I18N[this._langKey()] || I18N.en;
  }

  _entry() {
    if (!this._info || !Array.isArray(this._info.entries) || this._info.entries.length === 0) return null;
    const index = Math.min(Math.max(this._entryIndex, 0), this._info.entries.length - 1);
    return this._info.entries[index];
  }

  _layout() {
    return (this._info && this._info.layout) || {};
  }

  _eid(platform, key) {
    const entry = this._entry();
    if (!entry || !entry.entities) return "";
    const platformEntities = entry.entities[platform];
    return (platformEntities && platformEntities[key]) || "";
  }

  _state(platform, key) {
    const eid = this._eid(platform, key);
    if (!eid || !this._hass || !this._hass.states) return undefined;
    return this._hass.states[eid];
  }

  _label(platform, key) {
    const state = this._state(platform, key);
    const entry = this._entry();
    const deviceName = entry && entry.device ? entry.device.name : "";
    if (state && state.attributes && typeof state.attributes.friendly_name === "string") {
      let name = state.attributes.friendly_name;
      if (deviceName && name.startsWith(`${deviceName} `)) {
        name = name.slice(deviceName.length + 1);
      }
      const parts = name.split(" · ");
      return parts[parts.length - 1] || name;
    }
    const readable = String(key || "").replace(/_/g, " ");
    return readable.charAt(0).toUpperCase() + readable.slice(1);
  }

  _enumLabel(platform, key, value) {
    const text = clampText(value);
    if (!text) return null;
    if (this._hass && typeof this._hass.localize === "function") {
      try {
        const localized = this._hass.localize(
          `component.aps_housestorage.entity.${platform}.${key}.state.${text}`
        );
        if (localized) return localized;
      } catch (_) {
        /* Ignore localization failures and fall back to static labels. */
      }
    }
    const table = ENUM_LABELS[this._langKey()] || ENUM_LABELS.en;
    const manual =
      (table[platform] && table[platform][key] && table[platform][key][text]) ||
      (ENUM_LABELS.en[platform] && ENUM_LABELS.en[platform][key] && ENUM_LABELS.en[platform][key][text]);
    return manual || null;
  }

  _formatNumeric(state) {
    const raw = clampText(state.state);
    const number = Number(raw);
    if (raw.trim() === "" || !Number.isFinite(number)) return raw;
    const precision = state.attributes ? state.attributes.suggested_display_precision : undefined;
    const locale = this._langKey() === "zh" ? "zh-CN" : "en-US";
    if (typeof precision === "number" && precision >= 0) {
      const digits = Math.min(Math.floor(precision), 6);
      return number.toLocaleString(locale, {
        minimumFractionDigits: digits,
        maximumFractionDigits: digits,
      });
    }
    return number.toLocaleString(locale, { maximumFractionDigits: 6 });
  }

  _formatState(state, platform, key) {
    const t = this._t();
    if (!state) return "—";
    if (state.state === "unavailable") return t.unavailable;
    if (state.state === "unknown") return "—";
    if (platform === "binary_sensor" || platform === "switch") {
      return state.state === "on" ? t.on : t.off;
    }
    if (platform === "select") {
      return this._enumLabel("select", key, state.state) || String(state.state);
    }
    if (platform === "sensor" || platform === "number") {
      const enumLabel = this._enumLabel(platform, key, state.state);
      if (enumLabel !== null) return enumLabel;
    }
    const numeric = this._formatNumeric(state);
    const unit = state.attributes && state.attributes.unit_of_measurement;
    return unit ? `${numeric} ${unit}` : numeric;
  }

  _renderLoading() {
    this._built = false;
    const t = this._t();
    this._root.innerHTML = `<div class="center-card"><div class="spinner"></div><span>${escapeHtml(t.loading)}</span></div>`;
  }

  _renderEmpty() {
    this._built = false;
    const t = this._t();
    this._root.innerHTML = `<div class="center-card"><div class="error-title">${escapeHtml(t.emptyTitle)}</div><div class="error-message">${escapeHtml(t.emptyHint)}</div></div>`;
  }

  _renderError() {
    this._built = false;
    const t = this._t();
    this._root.innerHTML = `<div class="center-card"><div class="error-title">${escapeHtml(t.loadFailed)}</div><div class="error-message">${escapeHtml(this._loadError)}</div><button type="button" class="retry-btn" data-role="retry">${escapeHtml(t.retry)}</button></div>`;
  }

  _fieldHtml(platform, key) {
    return { platform, key, eid: this._eid(platform, key), label: this._label(platform, key) };
  }

  _renderToggleButton(field) {
    const eid = escapeHtml(field.eid);
    const label = escapeHtml(field.label);
    return `<button type="button" class="toggle" role="switch" aria-checked="false" aria-label="${label}" data-widget="switch" data-eid="${eid}" data-platform="${escapeHtml(field.platform)}" data-key="${escapeHtml(field.key)}"></button>`;
  }

  _renderNumberInput(field, extraClass = "") {
    const eid = escapeHtml(field.eid);
    const label = escapeHtml(field.label);
    return `<span class="num-input ${extraClass}"><input type="number" inputmode="decimal" step="any" class="number-input" data-widget="number" data-eid="${eid}" data-platform="${escapeHtml(field.platform)}" data-key="${escapeHtml(field.key)}" aria-label="${label}" /><span class="unit" data-unit-for="${eid}"></span></span>`;
  }

  _renderSelect(field) {
    const eid = escapeHtml(field.eid);
    const label = escapeHtml(field.label);
    return `<select class="select-input" data-widget="select" data-eid="${eid}" data-platform="${escapeHtml(field.platform)}" data-key="${escapeHtml(field.key)}" aria-label="${label}"></select>`;
  }

  _renderFieldRowSelect(field) {
    return `<div class="field-row"><span class="name">${escapeHtml(field.label)}</span>${this._renderSelect(field)}</div>`;
  }

  _renderToggleRow(field) {
    return `<div class="toggle-row"><span class="name">${escapeHtml(field.label)}</span>${this._renderToggleButton(field)}</div>`;
  }

  _renderNumberRow(field) {
    return `<div class="field-row"><span class="name">${escapeHtml(field.label)}</span>${this._renderNumberInput(field)}</div>`;
  }

  _renderMiniField(field) {
    return `<div class="mini-field"><div class="m-label">${escapeHtml(field.label)}</div>${this._renderNumberInput(field)}</div>`;
  }
  _renderMiniSensorField(field) {
    return `<div class="mini-field"><div class="m-label">${escapeHtml(field.label)}</div><span class="mini-value" data-widget="sensor" data-eid="${escapeHtml(field.eid)}" data-platform="${escapeHtml(field.platform)}" data-key="${escapeHtml(field.key)}">—</span></div>`;
  }

  _renderSensorRow(field) {
    return `<div class="field-row"><span class="name">${escapeHtml(field.label)}</span><span class="value-chip" data-widget="sensor" data-eid="${escapeHtml(field.eid)}" data-platform="${escapeHtml(field.platform)}" data-key="${escapeHtml(field.key)}">—</span></div>`;
  }

  _renderInlineCell(field) {
    const label = escapeHtml(field.label);
    if (field.platform === "switch") {
      return `<div class="inline-cell"><span class="name">${label}</span><div class="inline-body"><span class="pair-status" data-pair-status="${escapeHtml(field.eid)}"></span>${this._renderToggleButton(field)}</div></div>`;
    }
    if (field.platform === "number") {
      return `<div class="inline-cell"><span class="name">${label}</span><div class="inline-body">${this._renderNumberInput(field)}</div></div>`;
    }
    if (field.platform === "select") {
      return `<div class="inline-cell"><span class="name">${label}</span><div class="inline-body">${this._renderSelect(field)}</div></div>`;
    }
    return `<div class="inline-cell"><span class="name">${label}</span><div class="inline-body"><span class="value-chip" data-widget="sensor" data-eid="${escapeHtml(field.eid)}" data-platform="${escapeHtml(field.platform)}" data-key="${escapeHtml(field.key)}">—</span></div></div>`;
  }

  _touGroupsFromState() {
    const state = this._state("sensor", "tou_schedule");
    const groups = state && state.attributes && state.attributes.groups;
    return Array.isArray(groups) ? groups : [];
  }

  _touDraftFromWire(groups) {
    return (Array.isArray(groups) ? groups : []).map((group) => {
      const wireGroup = group && typeof group === "object" ? group : {};
      const weekdays = Array.isArray(wireGroup.W)
        ? wireGroup.W.map((day) => Number(day)).filter((day) => Number.isInteger(day) && day >= 1 && day <= 7)
        : [];
      const slots = (Array.isArray(wireGroup.TM) ? wireGroup.TM : []).map((wireSlot) => {
        const slot = wireSlot && typeof wireSlot === "object" ? wireSlot : {};
        const span = typeof slot.T === "string" && slot.T.length === 8 ? slot.T : "00000000";
        const start = `${span.slice(0, 2)}:${span.slice(2, 4)}`;
        const end = `${span.slice(4, 6)}:${span.slice(6, 8)}`;
        const functionCode = String(slot.F === undefined || slot.F === null ? "3" : slot.F);
        const mode = functionCode === "1" ? "charge" : functionCode === "2" ? "discharge" : "self_use";
        const fi = slot.FI && typeof slot.FI === "object" ? slot.FI : {};
        const defaultPower = mode === "charge" ? 1000 : mode === "discharge" ? -1000 : 0;
        const parsedPower = mode === "self_use" ? 0 : Number(fi.P !== undefined ? fi.P : defaultPower);
        return {
          start,
          end,
          mode,
          power: Number.isFinite(parsedPower) ? parsedPower : defaultPower,
          grid_charge: Number(fi.GC) === 1,
          grid_discharge: Number(fi.GD) === 1,
        };
      });
      return {
        enabled: String(wireGroup.E) !== "0",
        weekdays: Array.from(new Set(weekdays)).sort((a, b) => a - b),
        slots,
      };
    });
  }

  _ensureTouDraft() {
    if (this._touDraft !== null) return;
    const raw = this._touGroupsFromState();
    this._touDraft = this._touDraftFromWire(raw);
    this._touSignature = JSON.stringify(raw);
  }

  _syncTouFromState() {
    const raw = this._touGroupsFromState();
    const signature = JSON.stringify(raw);
    if (this._touDraft === null) {
      this._touDraft = this._touDraftFromWire(raw);
      this._touSignature = signature;
      return true;
    }
    if (this._touDirty || this._touSignature === signature) return false;
    this._touDraft = this._touDraftFromWire(raw);
    this._touSignature = signature;
    return true;
  }

  _renderTouEditor() {
    this._ensureTouDraft();
    const t = this._t().tou;
    const draft = this._touDraft || [];
    const disabled = this._touSaving;
    const groupsHtml = draft.length
      ? draft.map((group, gi) => this._renderTouGroup(group, gi, disabled)).join("")
      : `<div class="tou-empty">${escapeHtml(t.noGroups)}</div>`;
    return `
      <div class="tou-hint">${escapeHtml(t.hint)}</div>
      ${groupsHtml}
      <div class="tou-actions">
        <button type="button" class="tou-btn" data-tou-action="add-group"${disabled || draft.length >= 24 ? " disabled" : ""}>+ ${escapeHtml(t.addGroup)}</button>
        <span class="tou-spacer"></span>
        <button type="button" class="tou-btn danger" data-tou-action="clear"${disabled ? " disabled" : ""}>${escapeHtml(t.clear)}</button>
        <button type="button" class="tou-btn primary" data-tou-action="save"${disabled ? " disabled" : ""}>${escapeHtml(disabled ? t.saving : t.save)}</button>
      </div>
    `;
  }

  _renderTouGroup(group, gi, disabled) {
    const t = this._t().tou;
    const days = t.weekdays
      .map((label, index) => {
        const day = index + 1;
        const checked = Array.isArray(group.weekdays) && group.weekdays.includes(day);
        return `<label class="tou-day${checked ? " on" : ""}"><input type="checkbox" data-tou-field="weekday" data-gi="${gi}" data-day="${day}"${checked ? " checked" : ""}${disabled ? " disabled" : ""} /><span>${escapeHtml(label)}</span></label>`;
      })
      .join("");
    const slots = (group.slots || [])
      .map((slot, si) => this._renderTouSlot(slot, gi, si, disabled))
      .join("");
    const canAddSlot = (group.slots || []).length < 24 && !disabled;
    return `<div class="tou-group" data-gi="${gi}">
      <div class="tou-group-head">
        <label class="tou-check"><input type="checkbox" data-tou-field="enabled" data-gi="${gi}"${group.enabled ? " checked" : ""}${disabled ? " disabled" : ""} /><span>${escapeHtml(t.groupLabel(gi + 1))}</span></label>
        <button type="button" class="tou-icon-btn" data-tou-action="remove-group" data-gi="${gi}"${disabled ? " disabled" : ""} aria-label="${escapeHtml(t.removeGroup)}" title="${escapeHtml(t.removeGroup)}">✕</button>
      </div>
      <div class="tou-row">
        <span class="tou-row-label">${escapeHtml(t.weekdaysLabel)}</span>
        <div class="tou-days">${days}</div>
      </div>
      <div class="tou-slots">${slots || `<div class="tou-empty-slot">${escapeHtml(t.noSlots)}</div>`}</div>
      <div class="tou-actions">
        <button type="button" class="tou-btn" data-tou-action="add-slot" data-gi="${gi}"${canAddSlot ? "" : " disabled"}>+ ${escapeHtml(t.addSlot)}</button>
      </div>
    </div>`;
  }

  _touLimits() {
    const entry = this._entry();
    const limits = (entry && entry.limits) || {};
    const maxCharge = Number(limits.max_charge_power) > 0 ? Number(limits.max_charge_power) : 6000;
    const maxDischarge = Number(limits.max_discharge_power) > 0 ? Number(limits.max_discharge_power) : 6000;
    return { min: -maxDischarge, max: maxCharge };
  }

  _renderTouSlot(slot, gi, si, disabled) {
    const t = this._t().tou;
    const limits = this._touLimits();
    const modeOptions = ["charge", "discharge", "self_use"]
      .map(
        (mode) =>
          `<option value="${mode}"${slot.mode === mode ? " selected" : ""}>${escapeHtml(t.modes[mode])}</option>`
      )
      .join("");
    const powerField =
      slot.mode === "self_use"
        ? ""
        : `<label class="tou-inline"><span>${escapeHtml(t.power)} (W)</span><input class="tou-input tou-power" type="number" min="${limits.min}" max="${limits.max}" step="1" inputmode="numeric" data-tou-field="slot-power" data-gi="${gi}" data-si="${si}" value="${escapeHtml(slot.power)}"${disabled ? " disabled" : ""} /></label>`;
    let flagField = "";
    if (slot.mode === "charge") {
      flagField = `<label class="tou-flag"><input type="checkbox" data-tou-field="slot-grid-charge" data-gi="${gi}" data-si="${si}"${slot.grid_charge ? " checked" : ""}${disabled ? " disabled" : ""} /><span>${escapeHtml(t.gridCharge)}</span></label>`;
    } else if (slot.mode === "discharge") {
      flagField = `<label class="tou-flag"><input type="checkbox" data-tou-field="slot-grid-discharge" data-gi="${gi}" data-si="${si}"${slot.grid_discharge ? " checked" : ""}${disabled ? " disabled" : ""} /><span>${escapeHtml(t.gridDischarge)}</span></label>`;
    }
    return `<div class="tou-slot" data-gi="${gi}" data-si="${si}">
      <div class="tou-slot-main">
        <label class="tou-inline"><span>${escapeHtml(t.start)}</span><input class="tou-input tou-time" type="text" inputmode="numeric" maxlength="5" placeholder="HH:MM" data-tou-field="slot-start" data-gi="${gi}" data-si="${si}" value="${escapeHtml(slot.start)}"${disabled ? " disabled" : ""} /></label>
        <span class="tou-arrow">→</span>
        <label class="tou-inline"><span>${escapeHtml(t.end)}</span><input class="tou-input tou-time" type="text" inputmode="numeric" maxlength="5" placeholder="HH:MM" data-tou-field="slot-end" data-gi="${gi}" data-si="${si}" value="${escapeHtml(slot.end)}"${disabled ? " disabled" : ""} /></label>
        <label class="tou-inline"><span>${escapeHtml(t.mode)}</span><select class="tou-input tou-mode" data-tou-field="slot-mode" data-gi="${gi}" data-si="${si}"${disabled ? " disabled" : ""}>${modeOptions}</select></label>
        ${powerField}
        ${flagField}
        <button type="button" class="tou-icon-btn" data-tou-action="remove-slot" data-gi="${gi}" data-si="${si}"${disabled ? " disabled" : ""} aria-label="${escapeHtml(t.removeSlot)}" title="${escapeHtml(t.removeSlot)}">✕</button>
      </div>
    </div>`;
  }

  _renderTouEditorDOM() {
    if (!this._built) return;
    const host = this._root.querySelector('[data-role="tou-editor"]');
    if (!host) return;
    const draft = this._touDraft || [];
    const countEl = this._root.querySelector("[data-tou-count]");
    if (countEl) countEl.textContent = this._t().tou.groupsCount(draft.length);
    host.innerHTML = this._renderTouEditor();
  }

  _updateTouField(target) {
    const dataset = target && target.dataset;
    if (!dataset || !dataset.touField) return false;
    const field = dataset.touField;
    const gi = Number(dataset.gi);
    const si = dataset.si !== undefined ? Number(dataset.si) : -1;
    const draft = this._touDraft;
    const group = draft && draft[gi];
    if (!group) return false;
    this._touDirty = true;
    if (field === "enabled") {
      group.enabled = !!target.checked;
      return false;
    }
    if (field === "weekday") {
      const day = Number(dataset.day);
      if (target.checked) {
        if (!group.weekdays.includes(day)) group.weekdays.push(day);
        group.weekdays.sort((a, b) => a - b);
      } else {
        group.weekdays = group.weekdays.filter((value) => value !== day);
      }
      const pill = target.closest(".tou-day");
      if (pill) pill.classList.toggle("on", !!target.checked);
      return false;
    }
    const slot = group.slots && group.slots[si];
    if (!slot) return false;
    if (field === "slot-start") {
      slot.start = String(target.value).trim();
    } else if (field === "slot-end") {
      slot.end = String(target.value).trim();
    } else if (field === "slot-power") {
      slot.power = target.value;
    } else if (field === "slot-mode") {
      const previous = slot.mode;
      slot.mode = target.value;
      const powerText = String(slot.power === undefined || slot.power === null ? "" : slot.power).trim();
      if (slot.mode !== "self_use" && (powerText === "" || !Number.isFinite(Number(powerText)))) {
        slot.power = slot.mode === "charge" ? 1000 : -1000;
      }
      return previous !== slot.mode;
    } else if (field === "slot-grid-charge") {
      slot.grid_charge = !!target.checked;
    } else if (field === "slot-grid-discharge") {
      slot.grid_discharge = !!target.checked;
    }
    return false;
  }

  _saveTou() {
    if (this._touSaving) return;
    const groups = (this._touDraft || []).map((group) => ({
      enabled: !!group.enabled,
      weekdays: [...(group.weekdays || [])].sort((a, b) => a - b),
      slots: (group.slots || []).map((slot) => {
        const out = {
          start: String(slot.start || "").trim(),
          end: String(slot.end || "").trim(),
          mode: slot.mode,
        };
        if (slot.mode === "charge" || slot.mode === "discharge") {
          const rawPower = String(slot.power === undefined || slot.power === null ? "" : slot.power).trim();
          out.power = rawPower === "" ? null : Number(rawPower);
          if (slot.mode === "charge") out.grid_charge = !!slot.grid_charge;
          else out.grid_discharge = !!slot.grid_discharge;
        }
        return out;
      }),
    }));
    const entry = this._entry();
    const data = { groups };
    if (entry && entry.entry_id) data.entry_id = entry.entry_id;
    this._touSaving = true;
    this._actionError = "";
    if (this._errorTimer) {
      clearTimeout(this._errorTimer);
      this._errorTimer = null;
    }
    this._renderTouEditorDOM();
    this._hass
      .callService("aps_housestorage", "set_tou_schedule", data)
      .then(() => {
        this._touSaving = false;
        this._touDirty = false;
        this._syncTouFromState();
        if (!this._built) return;
        this._renderTouEditorDOM();
        this._update();
      })
      .catch((err) => {
        this._touSaving = false;
        if (this._built) this._renderTouEditorDOM();
        const message = (err && (err.message || err.error || err)) || this._t().actionFailed;
        this._showActionError(String(message));
      });
  }

  _renderControlGroup(group) {
    const t = this._t();
    const fields = (group.items || []).map((item) => this._fieldHtml(item.platform, item.key));
    const title = (t.modules && t.modules[group.id]) || group.id;
    if (group.kind === "tou") {
      this._ensureTouDraft();
      const count = t.tou.groupsCount((this._touDraft || []).length);
      return `<div class="module-card tou-card" data-card-id="${escapeHtml(group.id)}"><div class="module-title"><span class="module-mark"></span>${escapeHtml(title)}<span class="count" data-tou-count>${escapeHtml(count)}</span></div><div class="tou-editor" data-role="tou-editor">${this._renderTouEditor()}</div></div>`;
    }
    let body = "";
    if (group.mode === "pair") {
      body = `<div class="inline-pair">${fields.map((field) => this._renderInlineCell(field)).join("")}</div>`;
    } else if (group.id === "energy_strategy") {
      const select = fields.find((field) => field.platform === "select");
      const toggle = fields.find((field) => field.platform === "switch");
      const socFields = fields.filter((field) => field.platform === "number" || field.platform === "sensor");
      const callout = `<div class="tou-callout" data-tou-callout hidden><span>${escapeHtml(t.tou.modeHint)}</span><button type="button" class="tou-btn" data-tou-jump>${escapeHtml(t.tou.open)}</button></div>`;
      body = [
        select ? this._renderFieldRowSelect(select) : "",
        toggle ? this._renderToggleRow(toggle) : "",
        socFields.length
          ? `<div class="mini-grid">${socFields
              .map((field) => (field.platform === "number" ? this._renderMiniField(field) : this._renderMiniSensorField(field)))
              .join("")}</div>`
          : "",
        callout,
      ].join("");
    } else {
      body = fields
        .map((field) => {
          if (field.platform === "switch") return this._renderToggleRow(field);
          if (field.platform === "number") return this._renderNumberRow(field);
          if (field.platform === "select") return this._renderFieldRowSelect(field);
          return this._renderSensorRow(field);
        })
        .join("");
    }
    return `<div class="module-card" data-card-id="${escapeHtml(group.id)}"><div class="module-title"><span class="module-mark"></span>${escapeHtml(title)}<span class="count">${escapeHtml(t.itemCount(fields.length))}</span></div>${body}</div>`;
  }

  _renderDetailsSection(field) {
    const id = `${field.platform}:${field.key}`;
    return `<div class="detail-line"><span class="d-name">${escapeHtml(field.label)}</span><span class="d-val" data-diag="${escapeHtml(id)}">—</span></div>`;
  }

  _renderDiagnosticsGroup(group) {
    const t = this._t();
    const fields = (group.items || []).map((item) => this._fieldHtml(item.platform, item.key));
    const meta = (t.diag && t.diag[group.id]) || { title: group.id, desc: "" };
    const bodyRows = fields.map((field) => this._renderDetailsSection(field)).join("");
    if (group.kind === "alarms") {
      const dots = fields
        .map((field) => `<i data-alarm-dot="${escapeHtml(field.eid)}"></i>`)
        .join("");
      return `<details class="diag-group" data-diag-group="${escapeHtml(group.id)}"><summary class="diag-summary"><span class="diag-name"><strong>${escapeHtml(meta.title)}</strong><span>${escapeHtml(meta.desc)}</span></span><span class="alarm-summary"><span class="alarm-count" data-alarm-count>—</span><span class="alarm-dots">${dots}</span></span></summary><div class="diag-content"><div class="detail-grid">${bodyRows}</div></div></details>`;
    }
    if (group.kind === "raw_alarm") {
      return `<details class="diag-group" data-diag-group="${escapeHtml(group.id)}"><summary class="diag-summary"><span class="diag-name"><strong>${escapeHtml(meta.title)}</strong><span>${escapeHtml(meta.desc)}</span></span><span class="diag-meta" data-raw-status>—</span></summary><div class="diag-content"><div class="detail-grid">${bodyRows}</div></div></details>`;
    }
    return `<details class="diag-group" data-diag-group="${escapeHtml(group.id)}"><summary class="diag-summary"><span class="diag-name"><strong>${escapeHtml(meta.title)}</strong><span>${escapeHtml(meta.desc)}</span></span><span class="diag-meta">${escapeHtml(t.entityCount(fields.length))}</span></summary><div class="diag-content"><div class="detail-grid">${bodyRows}</div></div></details>`;
  }

  _build() {
    const info = this._info;
    if (!info || !info.entries || info.entries.length === 0) {
      this._renderEmpty();
      return;
    }
    const t = this._t();
    const entry = this._entry();
    const layout = this._layout();
    const device = entry.device || {};
    const metaChips = [];
    if (device.sw_version) {
      metaChips.push(`<span class="chip">${escapeHtml(t.firmware)} ${escapeHtml(device.sw_version)}</span>`);
    }
    if (device.hw_version) {
      metaChips.push(`<span class="chip">${escapeHtml(t.hardware)} ${escapeHtml(device.hw_version)}</span>`);
    }
    if (device.serial_number) {
      metaChips.push(`<span class="chip">${escapeHtml(t.serial)} ${escapeHtml(device.serial_number)}</span>`);
    }
    const picker =
      info.entries.length > 1
        ? `<label class="entry-picker"><span>${escapeHtml(t.device)}</span><select data-role="entry-picker">${info.entries
            .map(
              (item, index) =>
                `<option value="${index}" ${index === this._entryIndex ? "selected" : ""}>${escapeHtml(item.device && item.device.name)} (${escapeHtml(item.device && item.device.serial_number)})</option>`
            )
            .join("")}</select></label>`
        : "";

    const statusPills = (layout.status || [])
      .map((item) => {
        const field = this._fieldHtml(item.platform, item.key);
        const id = `${field.platform}:${field.key}`;
        return `<div class="status-pill"><div class="label">${escapeHtml(field.label)}</div><div class="value" data-status="${escapeHtml(id)}">—</div></div>`;
      })
      .join("");

    const controls = (layout.controls || [])
      .map((group) => this._renderControlGroup(group))
      .join("");

    const metrics = (layout.realtime || [])
      .map((item) => {
        const field = this._fieldHtml(item.platform, item.key);
        const id = `${field.platform}:${field.key}`;
        return `<div class="metric" data-metric="${escapeHtml(id)}"><div class="m-label">${escapeHtml(field.label)}</div><div class="m-value"><span class="m-val">—</span><span class="m-unit"></span></div></div>`;
      })
      .join("");

    const detailsRows = (layout.realtime_details || [])
      .map((item) => this._renderDetailsSection(this._fieldHtml(item.platform, item.key)))
      .join("");

    const energies = (layout.energies || [])
      .map((item) => {
        const field = this._fieldHtml(item.platform, item.key);
        const id = `${field.platform}:${field.key}`;
        return `<div class="energy-item" data-metric="${escapeHtml(id)}"><span class="e-label">${escapeHtml(field.label)}</span><span class="e-value"><span class="m-val">—</span><span class="m-unit"></span></span></div>`;
      })
      .join("");

    const diagGroups = (layout.diagnostics || [])
      .map((group) => this._renderDiagnosticsGroup(group))
      .join("");

    this._root.innerHTML = `
      <div class="crumb"><span>APS HouseStorage</span><span class="sep">/</span><strong>${escapeHtml(device.name)}</strong>${picker}</div>
      <div class="device-header">
        <div class="device-badge">APS</div>
        <div class="device-heading">
          <div class="device-title">${escapeHtml(device.name)}</div>
          <div class="device-sub">${escapeHtml(device.manufacturer || "APsystems")} · ${escapeHtml(t.singleDevice)}</div>
        </div>
        <span class="chip" data-role="online-chip"><span class="dot"></span><span data-role="online-text"></span></span>
        <div class="meta-chips">${metaChips.join("")}</div>
      </div>

      <div class="status-strip">${statusPills}</div>
      <div class="banner error" data-role="action-error" hidden></div>

      <div class="section-head"><span>${escapeHtml(t.controls)}</span><span class="hint">${escapeHtml(t.controlsHint((layout.controls || []).length))}</span></div>
      <div class="module-grid">${controls}</div>

      <div class="section-head"><span>${escapeHtml(t.realtime)}</span><span class="hint">${escapeHtml(t.realtimeHint)}</span></div>
      <div class="flat-card">
        <div class="metric-grid">${metrics}</div>
        <details class="detail-details">
          <summary>${escapeHtml(t.detailsSummary((layout.realtime_details || []).length))}</summary>
          <div class="detail-grid">${detailsRows}</div>
        </details>
      </div>

      <div class="section-head"><span>${escapeHtml(t.energy)}</span><span class="hint">${escapeHtml(t.energyHint)}</span></div>
      <div class="flat-card"><div class="energy-grid">${energies}</div></div>

      <div class="section-head"><span>${escapeHtml(t.diagnostics)}</span><span class="hint">${escapeHtml(t.diagnosticsHint)}</span></div>
      <div class="flat-card diag-list">${diagGroups}</div>
    `;
    this._built = true;
  }

  _scheduleUpdate() {
    if (this._updateScheduled) return;
    this._updateScheduled = true;
    const run = () => {
      this._updateScheduled = false;
      if (this._built) this._update();
    };
    if (typeof requestAnimationFrame === "function") {
      requestAnimationFrame(run);
    } else {
      setTimeout(run, 0);
    }
  }

  _isOnline(entry) {
    if (!entry || !entry.entities || !this._hass || !this._hass.states) return false;
    for (const platformEntities of Object.values(entry.entities)) {
      if (!platformEntities) continue;
      for (const entityId of Object.values(platformEntities)) {
        const state = this._hass.states[entityId];
        if (state && state.state !== "unavailable") return true;
      }
    }
    return false;
  }

  _update() {
    if (!this._built || !this._info || !this._hass) return;
    const t = this._t();
    const entry = this._entry();
    if (!entry) return;

    const online = this._isOnline(entry);
    const onlineChip = this._root.querySelector('[data-role="online-chip"]');
    const onlineText = this._root.querySelector('[data-role="online-text"]');
    if (onlineChip && onlineText) {
      onlineChip.classList.toggle("ok", online);
      onlineChip.classList.toggle("offline", !online);
      onlineText.textContent = online ? t.online : t.offline;
    }

    const banner = this._root.querySelector('[data-role="action-error"]');
    if (banner) {
      banner.hidden = !this._actionError;
      banner.textContent = this._actionError;
    }

    if (this._syncTouFromState()) this._renderTouEditorDOM();

    const workMode = this._state("select", "work_mode");
    const touCallout = this._root.querySelector("[data-tou-callout]");
    if (touCallout) touCallout.hidden = !workMode || workMode.state !== "time_of_use";

    for (const el of this._root.querySelectorAll("[data-status]")) {
      const [platform, key] = splitFieldId(el.dataset.status);
      el.textContent = this._formatState(this._state(platform, key), platform, key);
    }

    for (const el of this._root.querySelectorAll('[data-widget="switch"]')) {
      const eid = el.dataset.eid;
      const state = eid && this._hass.states ? this._hass.states[eid] : undefined;
      const unavailable = !state || state.state === "unavailable" || state.state === "unknown";
      const paused = this._pending.has(eid);
      const isOn = !!state && state.state === "on";
      el.disabled = unavailable || paused;
      el.classList.toggle("on", isOn);
      el.classList.toggle("busy", paused);
      el.setAttribute("aria-checked", isOn ? "true" : "false");
      const cell = el.closest(".inline-cell");
      if (cell) {
        const statusEl = cell.querySelector("[data-pair-status]");
        if (statusEl) statusEl.textContent = unavailable ? t.unavailable : isOn ? t.on : t.off;
      }
    }

    for (const el of this._root.querySelectorAll('[data-widget="select"]')) {
      this._syncSelect(el);
    }

    for (const el of this._root.querySelectorAll('[data-widget="number"]')) {
      this._syncNumber(el);
    }

    for (const el of this._root.querySelectorAll('[data-widget="sensor"]')) {
      const platform = el.dataset.platform;
      const key = el.dataset.key;
      const state = this._state(platform, key);
      if (!state) {
        el.textContent = "—";
      } else if (key.endsWith("_windows") && state.state !== "unavailable" && state.state !== "unknown") {
        el.textContent = `${this._formatNumeric(state)} ${t.configured}`;
      } else {
        el.textContent = this._formatState(state, platform, key);
      }
    }

    for (const el of this._root.querySelectorAll("[data-metric]")) {
      const [platform, key] = splitFieldId(el.dataset.metric);
      this._fillMetric(el, this._state(platform, key), platform, key);
    }

    for (const el of this._root.querySelectorAll("[data-diag]")) {
      const [platform, key] = splitFieldId(el.dataset.diag);
      el.textContent = this._formatState(this._state(platform, key), platform, key);
    }

    const layout = this._layout();
    const alarmGroup = (layout.diagnostics || []).find((group) => group.kind === "alarms");
    if (alarmGroup) {
      let active = 0;
      let unavailableCount = 0;
      for (const item of alarmGroup.items || []) {
        const eid = this._eid(item.platform, item.key);
        const state = eid && this._hass.states ? this._hass.states[eid] : undefined;
        const unavailable = !state || state.state === "unavailable" || state.state === "unknown";
        const isOn = !!state && state.state === "on";
        if (isOn) active += 1;
        if (unavailable) unavailableCount += 1;
        if (eid) {
          const dot = this._root.querySelector(`[data-alarm-dot="${eid}"]`);
          if (dot) {
            dot.classList.toggle("on", isOn);
            dot.classList.toggle("unavailable", unavailable);
          }
        }
      }
      const countEl = this._root.querySelector("[data-alarm-count]");
      if (countEl) {
        let text;
        if (active > 0) text = t.alarmActive(active);
        else if (unavailableCount > 0) text = t.unavailable;
        else text = t.noActiveAlarms;
        countEl.textContent = text;
        countEl.classList.toggle("alert", active > 0);
      }
    }

    const rawGroup = (layout.diagnostics || []).find((group) => group.kind === "raw_alarm");
    if (rawGroup && rawGroup.items && rawGroup.items.length > 0) {
      const item = rawGroup.items[0];
      const state = this._state(item.platform, item.key);
      const el = this._root.querySelector("[data-raw-status]");
      if (el) el.textContent = state ? t.enabled : t.disabled;
    }
  }

  _fillMetric(el, state, platform, key) {
    const t = this._t();
    const valEl = el.querySelector(".m-val");
    const unitEl = el.querySelector(".m-unit");
    if (!valEl || !unitEl) return;
    if (!state) {
      valEl.textContent = "—";
      unitEl.textContent = "";
      return;
    }
    if (state.state === "unavailable") {
      valEl.textContent = t.unavailable;
      unitEl.textContent = "";
      return;
    }
    if (state.state === "unknown") {
      valEl.textContent = "—";
      unitEl.textContent = "";
      return;
    }
    const enumLabel = this._enumLabel(platform, key, state.state);
    if (enumLabel !== null) {
      valEl.textContent = enumLabel;
      unitEl.textContent = "";
      return;
    }
    valEl.textContent = this._formatNumeric(state);
    unitEl.textContent = (state.attributes && state.attributes.unit_of_measurement) || "";
  }

  _syncSelect(select) {
    const key = select.dataset.key;
    const eid = select.dataset.eid;
    const state = eid && this._hass.states ? this._hass.states[eid] : undefined;
    const unavailable = !state || state.state === "unavailable" || state.state === "unknown";
    const paused = this._pending.has(eid);
    select.disabled = unavailable || paused;
    const options =
      state && state.attributes && Array.isArray(state.attributes.options)
        ? state.attributes.options
        : [];
    const signature = JSON.stringify([key, ...options]);
    if (select.dataset.optionsSig !== signature) {
      select.replaceChildren(
        ...options.map((option) => {
          const element = document.createElement("option");
          element.value = option;
          element.textContent = this._enumLabel("select", key, option) || String(option).replace(/_/g, " ");
          return element;
        })
      );
      select.dataset.optionsSig = signature;
    }
    const focused = this.shadowRoot.activeElement === select;
    if (!focused && !paused && state && !unavailable) {
      select.value = state.state;
    }
  }

  _syncNumber(input) {
    const eid = input.dataset.eid;
    const state = eid && this._hass.states ? this._hass.states[eid] : undefined;
    const unavailable = !state || state.state === "unavailable" || state.state === "unknown";
    const paused = this._pending.has(eid);
    const focused = this.shadowRoot.activeElement === input;
    input.disabled = unavailable || paused;
    const holder = input.closest(".num-input");
    const unitEl = holder ? holder.querySelector(".unit") : null;
    if (unitEl) {
      unitEl.textContent =
        (state && state.attributes && state.attributes.unit_of_measurement) || "";
    }
    if (state && state.attributes) {
      if (state.attributes.min !== undefined) input.min = state.attributes.min;
      if (state.attributes.max !== undefined) input.max = state.attributes.max;
      if (state.attributes.step !== undefined) input.step = state.attributes.step;
    }
    input.placeholder = unavailable ? "—" : "";
    if (!focused && !paused) {
      input.value = unavailable ? "" : state.state;
    }
  }

  _callService(domain, service, data) {
    const eid = data.entity_id;
    if (!eid || this._pending.has(eid)) return Promise.resolve();
    this._pending.add(eid);
    this._actionError = "";
    if (this._built) this._update();
    return this._hass
      .callService(domain, service, data)
      .catch((err) => {
        const message =
          (err && (err.message || err.error || err)) || this._t().actionFailed;
        this._showActionError(String(message));
      })
      .finally(() => {
        this._pending.delete(eid);
        if (this._built) this._update();
      });
  }

  _showActionError(message) {
    this._actionError = message;
    if (this._errorTimer) clearTimeout(this._errorTimer);
    this._errorTimer = setTimeout(() => {
      this._errorTimer = null;
      this._actionError = "";
      if (this._built) this._update();
    }, 7000);
    if (this._built) this._update();
  }

  _onClick(event) {
    const target = event.target;
    if (!target || typeof target.closest !== "function") return;
    if (target.closest('[data-role="retry"]')) {
      this._entryIndex = 0;
      this._info = null;
      this._infoPromise = this._loadInfo();
      return;
    }
    const touJump = target.closest("[data-tou-jump]");
    if (touJump) {
      const card = this._root.querySelector('[data-card-id="tou_schedule"]');
      if (card) {
        card.scrollIntoView({ behavior: "smooth", block: "start" });
        const focusTarget = card.querySelector("[data-tou-action], input, select, button");
        if (focusTarget) focusTarget.focus({ preventScroll: true });
      }
      return;
    }
    const touButton = target.closest("[data-tou-action]");
    if (touButton) {
      if (touButton.disabled || this._touSaving) return;
      const action = touButton.dataset.touAction;
      const gi = Number(touButton.dataset.gi);
      const si = touButton.dataset.si !== undefined ? Number(touButton.dataset.si) : -1;
      this._ensureTouDraft();
      const draft = this._touDraft || (this._touDraft = []);
      if (action === "add-group") {
        if (draft.length >= 24) return;
        draft.push({
          enabled: true,
          weekdays: [1, 2, 3, 4, 5],
          slots: [
            {
              start: "08:00",
              end: "12:00",
              mode: "charge",
              power: 1000,
              grid_charge: false,
              grid_discharge: false,
            },
          ],
        });
        this._touDirty = true;
        this._renderTouEditorDOM();
        return;
      }
      if (action === "remove-group") {
        if (Number.isInteger(gi) && gi >= 0 && gi < draft.length) {
          draft.splice(gi, 1);
          this._touDirty = true;
          this._renderTouEditorDOM();
        }
        return;
      }
      if (action === "add-slot") {
        const group = draft[gi];
        if (group && (group.slots || []).length < 24) {
          group.slots = group.slots || [];
          group.slots.push({
            start: "08:00",
            end: "12:00",
            mode: "charge",
            power: 1000,
            grid_charge: false,
            grid_discharge: false,
          });
          this._touDirty = true;
          this._renderTouEditorDOM();
        }
        return;
      }
      if (action === "remove-slot") {
        const group = draft[gi];
        if (group && Array.isArray(group.slots) && si >= 0 && si < group.slots.length) {
          group.slots.splice(si, 1);
          this._touDirty = true;
          this._renderTouEditorDOM();
        }
        return;
      }
      if (action === "clear") {
        this._touDraft = [];
        this._touDirty = true;
        this._renderTouEditorDOM();
        return;
      }
      if (action === "save") {
        this._saveTou();
        return;
      }
    }
    const toggle = target.closest('[data-widget="switch"]');
    if (toggle) {
      const eid = toggle.dataset.eid;
      if (!eid || this._pending.has(eid)) return;
      const state = this._hass.states[eid];
      if (!state || state.state === "unavailable" || state.state === "unknown") return;
      const service = state.state === "on" ? "turn_off" : "turn_on";
      this._callService("switch", service, { entity_id: eid });
    }
  }

  _onChange(event) {
    const target = event.target;
    if (!target || typeof target.matches !== "function") return;
    if (target.dataset && target.dataset.touField) {
      const rebuild = this._updateTouField(target);
      if (rebuild) this._renderTouEditorDOM();
      return;
    }
    if (target.matches('[data-role="entry-picker"]')) {
      const index = Number(target.value);
      if (Number.isInteger(index) && index >= 0 && index < this._info.entries.length) {
        this._entryIndex = index;
        this._actionError = "";
        this._touDraft = null;
        this._touSignature = null;
        this._touDirty = false;
        this._touSaving = false;
        this._build();
        this._update();
      }
      return;
    }
    if (target.matches('[data-widget="select"]')) {
      const eid = target.dataset.eid;
      if (!eid || this._pending.has(eid)) return;
      this._callService("select", "select_option", { entity_id: eid, option: target.value });
      return;
    }
    if (target.matches('[data-widget="number"]')) {
      const eid = target.dataset.eid;
      if (!eid || this._pending.has(eid)) return;
      const state = this._hass.states[eid];
      if (!state || state.state === "unavailable" || state.state === "unknown") return;
      const raw = String(target.value).trim();
      const value = Number(raw);
      if (raw === "" || !Number.isFinite(value)) {
        this._syncNumber(target);
        return;
      }
      if (Number(state.state) === value) return;
      this._callService("number", "set_value", { entity_id: eid, value });
    }
  }

  _onInput(event) {
    const target = event.target;
    if (!target || !target.dataset || !target.dataset.touField) return;
    const field = target.dataset.touField;
    if (field !== "slot-start" && field !== "slot-end" && field !== "slot-power") return;
    this._updateTouField(target);
  }

  _onKeydown(event) {
    const target = event.target;
    if (
      event.key === "Enter" &&
      target &&
      typeof target.matches === "function" &&
      target.matches('input[data-widget="number"]')
    ) {
      event.preventDefault();
      target.blur();
    }
  }
}

if (!customElements.get("aps-housestorage-panel")) {
  customElements.define("aps-housestorage-panel", ApsHouseStoragePanel);
}
