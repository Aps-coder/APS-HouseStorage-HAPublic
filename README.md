# APS HouseStorage for Home Assistant

通过局域网 HTTP 直接读取 APS 储能设备通信板数据，并在 Home Assistant 中控制储能工作模式。不经过云端，不依赖 APsystems 账号。

本仓库按产品线通用设计：一个集成、一个远程仓库，覆盖当前与后续产品。当前支持 F527 系列（ELS / ELT）。

> 当前为本地开发/体验版本（0.1.0）。

## 功能

- 设备、告警、实时量测、能量统计、工作模式、系统状态共 7 个只读接口
- 1 个可写接口：`POST /mode`（部分更新，写入后回读整包快照）
- 工作模式、AI 离线策略、并网/备电 SOC、零逆流/削峰功率、并网电流限制、ECO
- 分时策略（`energyStrategy.TMI`）配置：侧边栏面板直接编辑，或调用 `aps_housestorage.set_tou_schedule` 服务
- 自动注册侧边栏面板 `APS HouseStorage`：单设备、按功能模块分组展示控制 / 实时数据 / 电量 / 诊断，避免实体平铺混杂
- 14 个聚合告警二进制实体；原始告警字仅作为诊断属性，默认隐藏
- ELS / ELT 按设备型号自动适配，包括告警位宽（ELS 64/32/64，ELT 64/64/64）
- 写入失败按 409（忙）/ 503（配置保存失败）映射为可读错误，不静默吞掉

## 支持的产品

产品线：APS HouseStorage（ELT、ELS、LSA、LSH 等）。

| 产品 | 型号 | 适配方式 |
| --- | --- | --- |
| F527 系列 | ELT / ELS | 按 `/devices` 上报的 `type` 自动适配（含告警位宽差异） |
| 其他产品 | LSA / LSH 等 | 后续扩展加入，共用同一集成 |

新产品加入时扩展型号适配逻辑即可，共用同一集成与本仓库，不需要单独建仓库。

## 环境要求

- 通信板固件启用 `HomeAssistant` 宏（当前为 F527 系列），且与 HA 主机 LAN 互通
- DCM HTTP 服务提供 `/rpc` 转发口（集成通过 `/rpc` 转发帧访问板卡接口）
- Home Assistant 2024.6 或更高
- 板端 HTTP 端口可访问（默认 80）

## 安装（HACS 自定义仓库）

1. HACS → 右上角菜单 → **自定义存储库**
2. 仓库地址填本仓库 URL，类别选择 **Integration**
3. 安装 `APS HouseStorage`，重启 Home Assistant
4. 设置 → 设备与服务 → 添加集成 → 搜索 **APS HouseStorage**
5. 填写通信板 IP 和端口；集成会通过 DCM `/rpc` 转发口校验 `devices` 与 `systemstatus`

也可以把 `custom_components/aps_housestorage` 整个目录复制到 HA 配置目录的 `custom_components/` 下，重启后手动添加。

## 配置项

| 配置 | 默认 | 说明 |
| --- | --- | --- |
| 主机 | — | 通信板 IP 或主机名 |
| 端口 | 80 | 板端 HTTP 端口 |
| 扫描间隔 | 60 s | 5 个实时接口的轮询周期，最小 15 s |
| 原始告警字 | 开 | 是否轮询 `/alarmdetail` |
| 原始告警周期 | 300 s | 最小 60 s，失败时保留上一份数据 |

集成只创建一个设备条目，唯一 ID 为板端 `dev_id`。重复添加会直接中止。

## 主要实体

| 平台 | 示例 | 说明 |
| --- | --- | --- |
| sensor | AC power、PV power、CLS（充电截止 SOC）… | 只读上报值，实时量、能量统计与状态 |
| binary_sensor | 14 个聚合告警、电表在线、Modbus、发电机使能 | 告警来自 `/alarms` |
| select | Work mode、AI offline | 写 `/mode` |
| number | DLS、BUS、ZE/PS power、Grid current | 写 `/mode`，DLS/BUS 有前后校验 |
| switch | Zero export、Peak shaving、Grid current limit、ECO | 写 `/mode` |

写入约束：

- 充电/放电功率上限取 `/devices` 上报的 `max_charge_power` / `max_discharge_power`（缺省 ±6000 W）；并网电流限制 1–200 A
- 放电截止 SOC（DLS）不得高于备电 SOC（BUS），反之亦然
- 使能并网电流限制前，电流值必须 ≥ 1 A
- 板端忙返回 409、配置持久化失败返回 503，HA 会提示重试且不改变缓存状态

## 侧边栏面板

集成加载后会自动注册侧边栏入口 **APS HouseStorage**（图标 `mdi:home-battery`），页面内容与单个根设备（如 `APS ELT-12`）一致：

- **设备信息与状态条**：在线状态、固件/硬件/序列号；系统状态、并网状态、PCS 状态、SOC、电池温度
- **控制卡片**：能量策略（工作模式 / ECO / DLS / BUS / CLS 只读显示）、并网限流（使能 + 电流并列）、零功率导出、削峰填谷、分时策略编辑
- **实时数据**：核心指标置顶，电池/电气/控制细节折叠
- **电量统计**：10 项累计电量紧凑网格（充电 / 放电为并离网合计值）
- **诊断与高级**：系统/电表/EMS/并机/Modbus/控制面板/告警分组折叠展示

面板通过 WebSocket 命令 `aps_housestorage/panel_info` 获取布局与设备实体映射，实体状态变化时自动刷新且不会覆盖正在编辑的输入框；静态资源位于 `custom_components/aps_housestorage/frontend/aps-panel.js`，修改后需刷新浏览器/重启 HA 生效。

## 分时策略配置（TMI）

在侧边栏 **APS HouseStorage** 的“分时策略”卡片中可以直接增删分时组与时间段，选择生效星期、充电/放电/自发自用、功率及电网充放电开关，点击“保存策略”整体写回设备。

也可以通过服务 `aps_housestorage.set_tou_schedule` 配置（YAML / 自动化）：

```yaml
action: aps_housestorage.set_tou_schedule
data:
  groups:
    - enabled: true
      weekdays: [1, 2, 3, 4, 5]   # 1=周一 … 7=周日
      slots:
        - start: "00:00"
          end: "08:00"
          mode: charge            # charge | discharge | self_use
          power: 3000             # 不超过设备额定功率，按原值下发
          grid_charge: true       # 充电时段：是否允许电网取电
        - start: "08:00"
          end: "11:00"
          mode: discharge
          power: -1000
          grid_discharge: false   # 放电时段：是否允许向电网送电
        - start: "11:00"
          end: "24:00"
          mode: self_use          # 对应 FI: {}
```

约束与语义：

- `groups` 最多 24 组，每组 `slots` 最多 24 段；`weekdays` 可为空数组，每项 1–7
- 时间格式 `HH:MM`（或 `HHMM`），开始 00:00–23:59，结束 00:01–24:00，开始必须早于结束
- `charge` 下发 `F="1"` 与 `FI={"P","GC"}`；`discharge` 下发 `F="2"` 与 `FI={"P","GD"}`；`self_use` 下发 `F="3"` 与 `FI={}`
- 板端 `TMI` 出现即整组替换，因此保存/调用服务总是替换完整分时策略；传 `groups: []` 清空
- 校验失败、板端 409（忙）或 503（保存失败）会提示错误且设备策略保持不变
- 存在多个已加载的 APS HouseStorage 设备时需额外传 `entry_id`

## 本地模拟（开发者与用户体验）

仓库自带一个纯标准库模拟板，覆盖 7 个接口与模式写入，同时支持 `/rpc` 转发帧与扁平路径，支持 ELT/ELS、单相/双相/三相、忙与写失败注入。

```bash
# 终端 1：启动模拟板
python tools/mock_board.py --model elt --port 18080

# 浏览器或 curl 验证
curl http://127.0.0.1:18080/__state
curl -X POST http://127.0.0.1:18080/rpc -H "Content-Type: application/json" \
  -d '{"id":"1","type":"property","identifier":"devices","method":"get","sendType":8,"data":{}}'
```

在 HA 中添加集成时填写 `127.0.0.1` 和 `18080`，即可走完整的用户流程：校验、建条目、生成实体、切换模式、观察错误提示。

模拟 ELS 的 32 位中间告警字：

```bash
python tools/mock_board.py --model els --els-phases 2 --port 18081
```

## 运行测试

测试依赖 Python 3.12（与 HA 2025.1 测试框架匹配）：

```bash
py -3.12 -m venv .venv
# Windows
.venv\Scripts\python -m pip install -r requirements_test.txt
.venv\Scripts\python -m pytest
```

测试会用临时端口拉起模拟板，覆盖配置流、实体状态、ELS 告警布局、模式写入、409/503、DLS/BUS 校验、侧边栏面板布局/实体映射以及分时策略校验与整组替换。

## 已知限制

- 仅支持 HA 主动轮询，不支持板端推送
- 当前通过 DCM `/rpc` 转发帧调用接口（DCM 未提供扁平 REST 路由）
- 仅 `mode` 可写；其余接口写入返回 405
- 不做云端对接，也不读取 APsystems 云数据
- 明文 HTTP，仅应在可信局域网内使用
- 原始告警字是诊断信息，不要与 14 个聚合告警互相推导

## 发布前检查

- [ ] 确认版权主体与许可证（当前 Apache-2.0，Copyright 2026 APsystems；如有正式法人主体名请替换）
- [ ] 品牌图标授权后放入 `custom_components/aps_housestorage/brand/icon.png`，并移除 CI 中的 `ignore: brands`
- [ ] 如进入 HACS 默认商店，向 `hacs/default` 提交 PR
- [ ] 如需品牌图标托管，向 `home-assistant/brands` 提交 PR
- [ ] 对外发布内部协议文档前完成公司审批
