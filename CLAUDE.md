# EuTxGNN - 歐盟藥品老藥新用預測系統

---

## 📊 專案現況 (2026-03-05 更新)

### 已完成功能

| 功能 | 狀態 | 說明 |
|------|------|------|
| EMA 藥品資料整合 | ✅ | 642 個 EMA 核准藥品 |
| TxGNN 預測 | ✅ | 32,368 個藥物-適應症預測 |
| 證據收集系統 | ✅ | ClinicalTrials.gov + PubMed（過濾已知適應症） |
| 自動化監控 | ✅ | 每日兩次檢查新證據 |
| 健康新聞監控 | ✅ | 每小時抓取歐洲新聞 |
| 網站部署 | ✅ | https://eutxgnn.yao.care |

### 證據等級分布（藥物頁面）

| 等級 | 數量 | 說明 |
|------|------|------|
| L1 | 33 | Phase 3+ 臨床試驗證據 |
| L2 | 17 | Phase 2 臨床試驗證據 |
| L3 | 1 | 觀察性研究證據 |
| L4 | 3 | 臨床前/機制證據 |
| L5 | 588 | AI 預測（無臨床證據） |
| **總計** | **642** | |

### 證據收集進度

| 指標 | 數值 |
|------|------|
| 總藥物-適應症配對 | 32,368 |
| 已跳過（已知適應症） | 75 |
| 有效配對 | 32,293 |
| 已處理配對 | 500 (1.5%) |
| 待處理配對 | 31,793 |

### 自動化排程

| Workflow | 排程 | 功能 |
|----------|------|------|
| check-new-evidence | 每日 00:00, 12:00 UTC | 檢查 ClinicalTrials.gov 和 PubMed 新證據 |
| fetch-news | 每小時 | 抓取歐洲健康新聞 |
| pages | push 時 | 部署 Jekyll 網站 |

### 快取狀態

| 快取檔案 | 用途 |
|----------|------|
| `data/cache/clinicaltrials_cache.json` | ClinicalTrials.gov 基線（642 藥物） |
| `data/cache/pubmed_cache.json` | PubMed 基線（642 藥物） |

### 關鍵檔案

| 檔案 | 用途 |
|------|------|
| `scripts/collect_evidence.py` | 批次收集證據（手動執行） |
| `scripts/update_drug_evidence.py` | 更新藥物檔案證據等級 |
| `scripts/check_clinicaltrials.py` | 監控 ClinicalTrials.gov（自動化） |
| `scripts/check_pubmed.py` | 監控 PubMed（自動化） |
| `scripts/extract_drug_list.py` | 提取藥物清單 |
| `scripts/github_utils.py` | GitHub Issue 管理工具 |
| `data/cache/` | 快取檔案（避免重複通知） |
| `data/evidence/` | 證據收集結果 |

### 網站頁面

| 頁面 | 路徑 | 說明 |
|------|------|------|
| High Evidence | `/evidence-high/` | L1 (33) + L2 (17) 藥物 |
| Medium Evidence | `/evidence-medium/` | L3 (1) + L4 (3) 藥物 |
| AI Predictions | `/evidence-low/` | L5 (588) 藥物 |

---

## 🔄 繼續工作指南

### 下次開啟 Claude CLI 時

1. **進入專案目錄**
   ```bash
   cd /Users/lightman/yao.care/EuTxGNN
   ```

2. **查看專案狀態**
   ```bash
   head -80 CLAUDE.md
   ```

3. **檢查證據收集進度**
   ```bash
   cat data/evidence/evidence_summary.json
   ```

4. **檢查最近 GitHub Actions 執行狀況**
   ```bash
   gh run list --repo yao-care/EuTxGNN --limit 5
   ```

### 繼續收集證據

目前只處理了 505/32,368 個配對（1.6%），需要繼續收集：

```bash
# 收集 500 個配對的證據
MAX_PAIRS=500 uv run python scripts/collect_evidence.py

# 更新藥物檔案的證據等級
uv run python scripts/update_drug_evidence.py

# 提交變更
git add -A && git commit -m "Update evidence levels" && git push
```

### 手動觸發 GitHub Actions

```bash
# 觸發證據檢查 workflow
gh workflow run "Check New Evidence" --repo yao-care/EuTxGNN

# 查看執行狀態
gh run list --repo yao-care/EuTxGNN --limit 5
```

### 待辦事項

- [ ] 繼續收集更多證據（32,368 個配對中只處理了 505 個）
- [ ] 考慮新增 EMA 藥品核准監控（類似 TwTxGNN 的 TFDA 監控）
- [ ] 考慮新增歐洲臨床試驗註冊（EU CTR）監控

---

# TxGNN 國際化 SOP - 從初始化包建立地區藥品老藥新用預測系統

## 目標

將此初始化包轉換為您國家的藥品老藥新用預測系統。

**使用方式**：
1. 解壓縮 TxGNN_init.zip
2. 閱讀本文件，按照階段化流程執行
3. 將 `.template` 檔案改名並填入當地資訊
4. 執行預測流程

---

## 一、元件分類總覽

### 1.1 通用元件（直接使用，約 60-70%）

| 類別 | 檔案 | 說明 |
|------|------|------|
| **TxGNN 知識圖譜** | `data/node.csv`, `data/kg.csv` | 知識圖譜基礎資料（需下載） |
| **詞彙表提取** | `scripts/prepare_external_data.py` | 從 TxGNN 提取 DrugBank/疾病詞彙 |
| **藥名正規化** | `src/txgnn/mapping/normalizer.py` | 通用藥名標準化 |
| **DrugBank 映射** | `src/txgnn/mapping/drugbank_mapper.py` | 成分 → DrugBank ID |
| **KG 預測** | `src/txgnn/predict/repurposing.py` | 知識圖譜方法 |
| **DL 預測** | `src/txgnn/predict/txgnn_model.py` | 深度學習方法 |
| **通用收集器** | `collectors/clinicaltrials.py`, `pubmed.py`, `drugbank.py`, `ictrp.py` | 全球資料來源 |
| **收集器基類** | `src/txgnn/collectors/base.py` | 收集器介面 |

### 1.2 需在地化元件（約 30-40%）

| 類別 | 模板檔案 | 需修改內容 |
|------|----------|------------|
| **專案設定** | `pyproject.toml.template` | 專案名稱 |
| **欄位映射** | `config/fields.yaml.template` | 藥監局資料欄位對應 |
| **資料載入** | `src/txgnn/data/loader.py.template` | 載入邏輯 |
| **疾病映射** | `src/txgnn/mapping/disease_mapper.py.template` | DISEASE_DICT（當地語言→英文） |
| **資料處理** | `scripts/process_fda_data.py.template` | ZIP/JSON 解析 |
| **預測腳本** | `scripts/run_kg_prediction.py.template` | 微調欄位名稱 |
| **FHIR 生成** | `scripts/generate_fhir_resources.py.template` | URL 和管轄區域 |
| **新聞同義詞** | `data/news/synonyms.json.template` | 疾病/藥物同義詞 |
| **網站設定** | `docs/_config.yml.template` | 標題、URL |
| **SMART App** | `docs/smart/launch.html.template` | Client ID |
| **CI/CD** | `.github/workflows/pages.yml.template` | 部署設定 |

---

## 二、階段化實施流程

### Phase 0：專案初始化

**目標**：設定專案基礎

#### 步驟：

1. **重新命名專案**
   ```bash
   # 建議命名：{Country}TxGNN
   # 例：JpTxGNN, KrTxGNN, ThTxGNN
   mv TxGNN_init {Country}TxGNN
   cd {Country}TxGNN
   ```

2. **設定 pyproject.toml**
   ```bash
   mv pyproject.toml.template pyproject.toml
   # 編輯 pyproject.toml，修改 name 和 description
   ```

3. **下載 TxGNN 資料**
   ```bash
   mkdir -p data
   curl -L -o data/node.csv "https://dataverse.harvard.edu/api/access/datafile/7144482"
   curl -L -o data/kg.csv "https://dataverse.harvard.edu/api/access/datafile/7144484"
   ```

4. **安裝依賴**
   ```bash
   uv sync
   ```

**品質檢查點**：
- [ ] 專案已重新命名
- [ ] `pyproject.toml` 已修改
- [ ] `uv sync` 執行成功
- [ ] TxGNN 資料下載完成（node.csv ~15MB, kg.csv ~500MB）

---

### Phase 1：FDA 資料整合

**目標**：整合當地藥監局資料

#### 1.1 調查資料來源

常見藥監局資料來源：

| 國家 | 藥監局 | 資料來源 |
|------|--------|----------|
| 日本 | PMDA | https://www.pmda.go.jp/ |
| 韓國 | MFDS | https://nedrug.mfds.go.kr/ |
| 泰國 | Thai FDA | https://www.fda.moph.go.th/ |

**產出**：記錄資料來源 URL、格式、欄位說明

#### 1.2 建立欄位映射設定

```bash
mv config/fields.yaml.template config/fields.yaml
# 編輯 fields.yaml，填入欄位對應
```

**fields.yaml 範例（日本 PMDA）**：
```yaml
country_code: JP
language: ja
regulatory_agency: PMDA

field_mapping:
  license_id: "承認番号"
  brand_name_local: "販売名"
  brand_name_en: "一般名"
  ingredients: "有効成分"
  indication: "効能・効果"
  dosage_form: "剤形"
  status: "承認状況"

withdrawn_statuses:
  - "取消"
  - "回収"
```

#### 1.3 實作資料載入器

```bash
mv src/txgnn/data/loader.py.template src/txgnn/data/loader.py
# 編輯 loader.py，實作載入邏輯
```

#### 1.4 實作資料處理腳本

```bash
mv scripts/process_fda_data.py.template scripts/process_fda_data.py
# 編輯並執行
uv run python scripts/process_fda_data.py
```

**品質檢查點**：
- [ ] `config/fields.yaml` 建立完成
- [ ] `loader.py` 能正確載入資料
- [ ] `process_fda_data.py` 執行成功
- [ ] `data/raw/{country}_fda_drugs.json` 產生

---

### Phase 2：疾病映射

**目標**：建立當地語言 → 英文疾病對照

#### 2.1 建立 DISEASE_DICT

```bash
mv src/txgnn/mapping/disease_mapper.py.template src/txgnn/mapping/disease_mapper.py
# 編輯 disease_mapper.py，填入 DISEASE_DICT
```

**目標數量**：150-200 個疾病詞條

**分類建議**：

| 分類 | 建議數量 |
|------|----------|
| 心血管系統 | 15-20 |
| 呼吸系統 | 10-15 |
| 消化系統 | 15-20 |
| 神經系統 | 10-15 |
| 精神疾病 | 8-12 |
| 內分泌系統 | 10-15 |
| 肌肉骨骼 | 10-15 |
| 皮膚疾病 | 10-15 |
| 泌尿系統 | 8-12 |
| 眼科 | 5-8 |
| 耳鼻喉 | 5-8 |
| 感染症 | 10-15 |
| 過敏 | 5-8 |
| 婦科 | 8-12 |
| 腫瘤/癌症 | 10-15 |
| 一般症狀 | 15-20 |

#### 2.2 建立新聞同義詞

```bash
mv data/news/synonyms.json.template data/news/synonyms.json
# 編輯 synonyms.json，填入當地語言同義詞
```

**品質檢查點**：
- [ ] DISEASE_DICT 有 150+ 詞條
- [ ] 涵蓋所有主要疾病分類
- [ ] `synonyms.json` 建立完成

---

### Phase 3：KG 預測流程

**目標**：執行知識圖譜預測

#### 執行步驟：

```bash
# 1. 準備詞彙表
uv run python scripts/prepare_external_data.py

# 2. 設定預測腳本
mv scripts/run_kg_prediction.py.template scripts/run_kg_prediction.py
# 編輯並執行

# 3. 執行預測
uv run python scripts/run_kg_prediction.py
```

#### 預期產出：

| 檔案 | 預期內容 |
|------|----------|
| `data/external/drugbank_vocab.csv` | ~7,958 個藥物 |
| `data/external/disease_vocab.csv` | ~17,081 個疾病 |
| `data/external/drug_disease_relations.csv` | ~80,127 個關係 |
| `data/processed/repurposing_candidates.csv` | 視藥品數量而定 |

**品質檢查點**：
- [ ] 詞彙表正確產生
- [ ] `repurposing_candidates.csv` 產生
- [ ] DrugBank 映射率 > 30%
- [ ] 疾病映射率 > 20%

---

### Phase 4：網站與 FHIR

**目標**：部署文件網站與 FHIR API

#### 4.1 Jekyll 設定

```bash
mv docs/_config.yml.template docs/_config.yml
# 編輯 _config.yml，修改標題、URL、語言
```

#### 4.2 FHIR 資源設定

```bash
mv scripts/generate_fhir_resources.py.template scripts/generate_fhir_resources.py
# 編輯 BASE_URL 和 JURISDICTION
uv run python scripts/generate_fhir_resources.py
```

#### 4.3 SMART App 設定

```bash
mv docs/smart/launch.html.template docs/smart/launch.html
# 編輯 CLIENT_ID
```

#### 4.4 本地測試

```bash
cd docs
bundle install
bundle exec jekyll serve
# 訪問 http://localhost:4000
```

**品質檢查點**：
- [ ] Jekyll 本地建置成功
- [ ] `/fhir/metadata` 可存取
- [ ] FHIR 資源正確產生

---

### Phase 5：證據收集

**目標**：設定證據收集器

#### 5.1 建立當地 FDA 收集器

建立 `src/txgnn/collectors/{country}fda.py`：

```python
from .base import BaseCollector, CollectorResult

class {Country}FDACollector(BaseCollector):
    source_name = "{country}fda"

    def search(self, drug: str, disease: str | None = None) -> CollectorResult:
        # 實作搜尋邏輯
        pass
```

#### 5.2 區域臨床試驗註冊

ICTRP 涵蓋的區域註冊：
- 日本：JPRN (UMIN-CTR, JapicCTI)
- 韓國：CRIS
- 泰國：TCTR

**品質檢查點**：
- [ ] 當地 FDA 收集器建立
- [ ] ClinicalTrials.gov 收集器正常
- [ ] PubMed 收集器正常

---

### Phase 6：新聞監測

**目標**：設定健康新聞監測

#### 6.1 設定關鍵字模式

建立 `scripts/generate_news_keywords.py`，參考 TwTxGNN 版本。

#### 6.2 新增當地新聞來源

建立 `scripts/fetchers/{country}_news.py`

**品質檢查點**：
- [ ] `keywords.json` 產生
- [ ] 新聞爬蟲正常運作

---

### Phase 7：驗證與部署

**目標**：端對端驗證並部署

#### 7.1 設定 GitHub Actions

```bash
mv .github/workflows/pages.yml.template .github/workflows/pages.yml
# 編輯部署設定
```

#### 7.2 完整流程測試

```bash
uv run python scripts/process_fda_data.py
uv run python scripts/prepare_external_data.py
uv run python scripts/run_kg_prediction.py
uv run python scripts/generate_fhir_resources.py
```

#### 7.3 品質指標

| 指標 | 台灣參考值 | 目標 |
|------|-----------|------|
| FDA 藥品總數 | 71,552 | 記錄 |
| 有效藥品比例 | 33% | > 20% |
| DrugBank 映射率 | 73.87% | > 50% |
| 疾病映射率 | 44.85% | > 30% |
| 預測候選數 | 142,328 | 記錄 |

**品質檢查點**：
- [ ] 端對端流程通過
- [ ] GitHub Pages 部署成功
- [ ] SMART App 可從 SMART Launcher 啟動

---

## 三、關鍵檔案詳解

### 3.1 `config/fields.yaml`

欄位映射設定檔，定義藥監局資料欄位與標準欄位的對應關係。

### 3.2 `src/txgnn/data/loader.py`

資料載入器，根據 `fields.yaml` 載入並過濾藥品資料。

### 3.3 `src/txgnn/mapping/disease_mapper.py`

疾病映射模組，包含 `DISEASE_DICT`（當地語言→英文對照表）。

### 3.4 `scripts/process_fda_data.py`

資料處理腳本，將原始資料轉換為標準 JSON 格式。

---

## 四、GitHub Actions 設定

### 需設定的 Workflow：

| Workflow | 功能 | 需修改 |
|----------|------|--------|
| `pages.yml` | Jekyll 部署 | URL |
| `link-check.yml` | 連結檢查 | 無 |
| `check-new-evidence.yml` | 證據檢查 | 無 |

### 需設定的 Secrets：

| Secret | 用途 |
|--------|------|
| `GITHUB_TOKEN` | 自動提供 |
| `NCBI_API_KEY` | PubMed API（可選，提高速率限制） |

---

## 五、驗證清單

### 總體完成檢查

- [ ] Phase 0：專案初始化完成
- [ ] Phase 1：FDA 資料整合完成
- [ ] Phase 2：疾病映射完成
- [ ] Phase 3：KG 預測完成
- [ ] Phase 4：網站與 FHIR 完成
- [ ] Phase 5：證據收集完成
- [ ] Phase 6：新聞監測完成
- [ ] Phase 7：驗證與部署完成

### YMYL 檢查（醫療內容必檢）

- [ ] 免責聲明：「僅供研究參考，不構成醫療建議」
- [ ] 預測結果標註：「需經臨床驗證」
- [ ] 資料來源標註完整

---

## 六、附錄：區域特殊考量

### 日本 (PMDA)
- 資料格式：可能有 Shift-JIS 編碼
- 藥名：漢字/平假名/片假名混用
- 臨床試驗：JPRN (UMIN-CTR, JapicCTI, JMACCT)

### 韓國 (MFDS)
- 資料格式：UTF-8
- 藥名：韓文 + 英文音譯
- 臨床試驗：CRIS

### 泰國 (Thai FDA)
- 資料格式：UTF-8
- 藥名：泰文 + 英文
- 臨床試驗：TCTR

### 常見挑戰

1. **成分名稱變異**：同一藥物可能有不同鹽類形式
2. **品牌名映射**：當地品牌名需對應到國際名稱
3. **適應症文字解析**：不同語言的標點符號慣例不同
4. **日期格式**：各地區日期格式不同
5. **狀態碼**：有效/註銷的術語不同

---

## 常用命令

```bash
# 安裝依賴
uv sync

# 處理 FDA 資料
uv run python scripts/process_fda_data.py

# 準備詞彙表資料
uv run python scripts/prepare_external_data.py

# 執行知識圖譜預測
uv run python scripts/run_kg_prediction.py

# 生成 FHIR 資源
uv run python scripts/generate_fhir_resources.py

# 本地測試網站
cd docs && bundle exec jekyll serve

# 執行測試
uv run pytest tests/ -v
```

---

## 注意事項

- 本專案結果僅供研究參考，不構成醫療建議
- 老藥新用候選需經過臨床驗證才能應用
- 所有網站頁面需包含 YMYL 免責聲明

---

## 藥物頁查核機制（2026-11-12 起）

用戶 2026-11-12 決定：30 站各有自己的查核機制，核心流程比照 TwTxGNN（Tw 的 CLAUDE.md「藥物頁人工查核紀錄」「藥物頁許可證表與張數」兩節）。
本站照 UsTxGNN 的試做版建立，規則與程式都在本 repo，頁面文字用英文、依據是歐洲藥品管理局（EMA）的集中許可資料。

| 環節 | 本站檔案 | 說明 |
|------|----------|------|
| 查核紀錄 | `docs/_data/drug_reviews.json` | 單一真實來源，欄位同 Tw（correct／annotate／rereview／rereview_result／header_level／description_level、history、status） |
| 套用 | `scripts/apply_drug_reviews.py` | 套到 `docs/_drugs/*.md`：查核框 `<!-- review:begin id -->`、每頁「## Review Log」表；可重複執行；`--check` 只檢查、`--touch` 連 last_modified_at 一起改 |
| 頁首等級 | `src/eutxgnn/regulatory/page_format.py` | 頁首＝Quick Overview「Evidence Level」格的**第一個**等級（主預測）。2026-11-12 實測本站現有頁面全部是這個規則（第一個等級跟格內最高等級不同的頁也照第一個），照實寫成程式；Tw 是整格取最高，本站不同 |
| 撤回預測 | `src/eutxgnn/regulatory/withdrawn.py` | verdict=withdraw 的預測不進證據監測（`scripts/extract_drug_list.py`）、搜尋索引與 FHIR（母目錄 `.claude/rebuild_search_index.py`、`.claude/sync_fhir_levels.py` 會讀本站這支） |
| 許可證 | `scripts/sync_license_tables.py`（程式表前後有 `<!-- licenses:begin/end -->` 標記）、`snapshots/eu_licenses.json.gz`、`scripts/build_license_snapshot.py`、`src/eutxgnn/regulatory/licenses.py` | 快照存事實層與本藥號碼、程式表列；gate 依快照驗市場段落的號碼屬於本藥、狀態列與張數列＝事實層、表格列狀態不跟事實相反 |
| 刪改轉紀錄 | `scripts/reviews_from_edits.py` | 依 git 前後版本或依成分重建刪句後（`scripts/license_rebuild_run.py` 會自動跑）把正文刪改轉成 correct 紀錄 |
| 待查清單 | `docs/_data/drug_reviews_uncertain.json`、`scripts/check_original_indications.py` | 原適應症交叉驗證；本站證據包的許可證紀錄目前沒有適應症文字時，可比對 0 頁（程式照實回報） |
| gate | `scripts/check_seo_docs.py` 第 18–21 項 | 紀錄都已套用、許可證＝快照、頁首等級、撤回預測沒有對外發布 |

原則（同 Tw）：基本事實照主管機關資料更正；模型預測原文不刪不改寫，只加註；證據等級與決策只經重審（rereview → rereview_result）變更。

改頁之後要跑：

```bash
python3 scripts/apply_drug_reviews.py          # 重套查核紀錄（sync_notes_to_docs.py、license_rebuild_run.py、每週排程結尾都會自動跑）
python3 scripts/build_license_snapshot.py --ws <工作目錄>   # 證據包或事實層變了才要（排程會自動跑）
python3 scripts/check_seo_docs.py              # 必須 exit 0
```

2026-10-31～11-06 許可證修正時直接刪掉的矛盾子句（10-31 fd396bc5dc、11-06 7a71842760／aa1f2cd5fb／dfa8df9667／46cc020fc2／ee5c125fb7／76948f4ff3），2026-11-12 由 scripts/reviews_from_edits.py 依 git 前後版本轉入。
`scripts/sync_notes_to_docs.py` 依 notes 重寫整頁時會重套紀錄，notes 裡的舊錯句會被紀錄再更正一次。
2026-11-12 正文許可證狀態對事實層的掃描：atosiban 正文寫「EU 已不再許可」，EMA 兩張皆 Authorised，以 `eu-lic-20261112-atosiban-1` 刪掉這個子句；其他頁的張數句與事實層一致。

## 作用機轉段的資料來源與查核機制（2026-11-19）

用戶 2026-11-19 決定把 NZTxGNN 同日的作法推到各站（seo-ops 轉交：搜「<藥名> mechanism of action」落在藥物頁排名 30–99，因為頁面寫「作用機轉資料不可得」）。
2026-11-19 量測：本站公開藥物頁（排除 noindex、轉址頁）有 430 頁在正文章節寫這種句子（證據包 drugbank.source＝vocab_only、沒有作用機轉文字，AI 照實寫「沒有資料」；本站最常見的寫法：「Detailed mechanism of action data is not available in the data compiled for this report.」）。
作用機轉是藥物本身的基本藥理事實、不是模型預測，所以照查核機制補：每段都節錄官方仿單或資料庫原文、附可點的出處與取用日期，不自己寫。

- 來源（理由同 NZTxGNN/CLAUDE.md 同名一節）：美國 FDA 核准仿單（openFDA drug label，連結到 NLM DailyMed 同一份 SPL setid；FDA 仿單是美國政府公開資料），美國沒有仿單時用 ChEMBL drug mechanism 表（CC BY-SA 3.0）；證據包的 DrugBank 欄位只有 vocab，DrugBank 文字授權也不允許轉載，不用。
  2026-11-19 這次用 openFDA 的 drug label 全量下載檔（download.open.fda.gov，同一批資料，只留 human prescription 仿單；`--fda-bulk <目錄>`），不吃 API 每日 1,000 次配額；之後少量重跑可直接用 API（不給 `--fda-bulk`）。快取目錄各站共用。
- `scripts/build_mechanism_reviews.py --cache <目錄> [--fda-bulk <目錄>]`：掃公開頁正文章節（排除結論／下一步的待辦、安全性、摘要、總覽表、查核紀錄、免責聲明等）裡同時有「作用機轉」「資料」「沒有」字樣的短句（本站語言的字樣在檔內 L 的 KW／DATA／NEG／EXCL）→ 依 front matter monitor_inn（INN 另對 USAN，表在 US_NAME）查 openFDA，選仿單規則同 NZ：只用單一成分、主成分名（去鹽類；酯類要相同）跟本頁相同的處方藥仿單；排序全身給藥→節錄夠長→有 12.1→有品牌名→版本新；美國只有複方仿單的只節錄 12.1 裡講本藥成分的句子並寫明是複方；節錄照原文 2～4 句、不改寫。
  紀錄寫進 `docs/_data/drug_reviews.json`（action＝mechanism，id `eu-moa-<日期>-<藥>-1`，sources 附 url、accessed、excerpt、label_version、section、set_id 或 chembl_id）；仿單與 ChEMBL 都沒有的，列進 `docs/_data/drug_reviews_uncertain.json`（source＝mechanism of action，附原因）。已有紀錄或已列待查的頁不重抓。`--list` 只列仍寫「不可得」的頁。
- 替換句格式：「According to the … section of the US FDA-approved prescribing information for <藥>: "…" ([DailyMed: …](…), label version …; accessed …)」。只換「不可得」那一句（英文站句首子句後接 so／but 的後半句是 AI 推論，保留），不加框；查核紀錄表列原句與出處。模型預測與其他正文不動。
- 2026-11-19 結果：404 頁寫入紀錄（美國仿單 357、ChEMBL 47），26 頁列待查（美國沒有單一成分處方藥仿單、仿單段落不是作用機轉，且 ChEMBL 沒有已核准分子的機轉紀錄；多是胺基酸、維生素、礦物質、賦形劑、生物製劑或只在別國上市的藥）。
- `scripts/apply_drug_reviews.py` 支援 mechanism；gate 第 22 項（`scripts/check_seo_docs.py`，函式在 build_mechanism_reviews.gate_errors）：公開頁仍寫「不可得」、既沒有 mechanism 紀錄也沒列待查的，擋下；有紀錄沒套上的由查核紀錄那一項擋。
- 注意：節錄的是美國仿單，劑型與適應症可能跟本站市場的產品不同（例如取到外用仿單）；文字上已寫明是美國 FDA 核准仿單。`sync_notes_to_docs.py` 整頁重寫後會重套紀錄（claim 是頁面原句）；報告重產、原句改寫後要再跑 build_mechanism_reviews.py。
- 2026-11-20 補做：程式更新：同頁不只一句「不可得」時每句各一筆紀錄（-1、-2…）；同頁別筆紀錄的更正文字、錨點與已套上的節錄不再當成「不可得」句；gate 改成公開頁仍寫「不可得」、又沒列待查就擋（不再只看該頁有沒有紀錄）。
- 2026-11-20 試跑母目錄「交付前驗證」規則時補做：偵測改成原條件不動、另加新增寫法（L2，比中的再用 NOT 排除以缺資料為前提的模型推論），字樣用獨立、更寬的偵測全量掃出的候選句逐句標註校準（A 沒有漏、B 沒有誤中）；偵測漏抓的「不可得」句補 3 筆紀錄；節錄後面接著 AI 說明「上面描述依據」的句子（會讀成美國仿單的出處）19 筆改成那句在節錄前（原文不改，只換順序）；以上同 id 重發，前版存 history。程式另加 reorder_src_tail、同頁已引用同一段節錄時改指向上方（產生器 txgnn/.claude/moa_rollout_20261119/fix_20261120/）。
- 2026-12-01 放寬比對重抓（用戶決定「放寬比對重跑，查不到的結案」）：`scripts/build_mechanism_reviews.py` 原規則不動，另加一組只在原規則找不到時才試的規則（PRODRUG_MOIETIES：前驅藥載體與鹽類字樣，例 olmesartan medoxomil、perindopril erbumine，每筆附理由，不同的活性酯照舊不放寬；US_NAME_EXTRA：INN→USAN 補表，例 calcipotriol→calcipotriene；keep_own_tokens：藥名本身就是鹽類字樣的 arginine、magnesium sulfate 等以前被當成沒有 INN），`--retry-uncertain` 重抓已列待查的頁。結果：作用機轉待查 open 26 項 → 0；找到來源 0 頁（0 筆：美國仿單 0、ChEMBL 0），仍查不到的 26 頁標 unresolvable（searched 列出試過的名稱與來源），頁面已不寫「不可得」的 0 項標 resolved。

## 說明頁與證據等級頁的在地資料（2026-11-19）

用戶 2026-11-19 決定的第一批改版（母目錄 `.claude/gen_local_pages_20261119.py` 產生，不逐站手改）：說明頁（about／guide／sources／downloads／methodology，自有結構站只有證據等級頁與隱私頁）加本站資料區塊（`<!-- local-facts -->`）、證據等級頁的事實段與藥名表（`<!-- tier-facts -->`、`<!-- tier-table -->`）、隱私頁的適用法律／權利／著作權與資料來源段（`<!-- privacy-law -->`）；en／es／de 樣板站的共用長段落縮成一段（`<!-- local-condensed -->`）。
資料檔 `docs/_data/local_facts.json`、`docs/_data/evidence_tier_facts.json` 由 `scripts/local_facts.py`（＝母目錄 `.claude/local_facts_lib.py`）依藥物頁、許可證快照、查核紀錄、FHIR 算；`apply_drug_reviews.py`、許可證快照程式結尾會自動 `--write`，`check_seo_docs.py` 跑 `--check` 擋過期。跨站欄位（cross：本站獨有預測、30 站中位數）與頁面區塊只由母目錄產生器更新；藥物頁改等級、noindex 或預測後要在母目錄重跑。

## 藥物頁 description 句尾在地化（2026-11-19）

用戶 2026-11-19 決定（「藥物頁簡述在地化」，SEO 工具判定 30 站藥物頁近似重複，原因之一是 description 句尾都是同一句「原適應症：本地資料未記載」）：公開藥物頁（排除 noindex、轉址頁）front matter description 句尾的「Approved use: Not recorded in the local data」換成本站許可證快照事實層（`snapshots/*_licenses.json.gz`，經 `src/*/regulatory/licenses.py` 的 snapshot()）的品項數句子，資料名稱照本站口徑：EMA 集中許可。藥名、預測新適應症、等級字樣不動（母目錄 sync_description_levels.py 照舊對得到）；已有原適應症原文的頁不動。
例：cilastatin「Approved use: Not recorded in the local data」→「In the EU: 1 EMA central authorisation (1 valid)」；2026-11-19 改了 8 頁。
由母目錄 `.claude/drug_meta_description.py --apply --site EuTxGNN` 產生（站上複本 `tools/txgnn/.claude/drug_meta_description.py --apply --root .`），改動記在 `docs/_data/description_local_log.json`（pages＝目前句尾與原字樣、entries＝每次改動前後整行，可還原）。快照數字變了重跑會換新數字；`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾會自動 --apply，`check_seo_docs.py` 跑 --check 擋「還是未記載句尾」或「數字跟快照不符」。只改 front matter，lastmod_fix 不算正文改動、last_modified_at 不動。
同日修：`apply_drug_reviews.py`、`build_license_snapshot.py` 結尾重算 local_facts 的 atexit 掛鉤在結束時取不到 `__file__`（NameError，之前其實沒跑成），改成先算好路徑。

## 正文許可證張數由程式改寫（2026-11-24）

用戶 2026-11-24 決定（各站「許可證張數與狀態不再每週過期」）：本站市場段落的許可證表早已由程式產生（scripts/sync_license_tables.py，2026-11-06／11-12），這次只補 B「正文張數自動改寫」，並把程式表接進每週排程。
- `scripts/rewrite_license_counts.py`＋`src/eutxgnn/regulatory/count_prose.py`（照 CaTxGNN／KrTxGNN／MyTxGNN 移植，英文 EMA 句型：「N valid EU marketing authorisations」「X of Y authorisations are valid」「Of the N authorisations, M are valid」「N authorisations have been withdrawn」）依快照事實層改寫；
  有保留、講證據包或查詢、相對數（further、remaining…）、劑型、複方、點名列舉（括號或冒號後列品名）、EMEA/H/C 號碼、國家許可／其他國家、過去式、講表格顯示筆數的句子不動；0／1 張的單複數、both、文字數詞跨 1、「all … valid」而有非有效的前提句不改、`--list` 列出（`--uncertain` 加進待查清單）。不寫查核框；gate 第 23 項擋「再跑一次會變」。
- 誰會跑：`scripts/apply_drug_reviews.py`（非 --check）結尾先 `sync_license_tables.run()`（依 data/bundles 重排程式表，沒有 data/ 時不動）再改寫張數；`scripts/build_license_snapshot.py` 寫完快照後同樣兩步（`--no-rewrite` 不跑；不給 `--ws` 時不重建快照、只跑這兩步）——母目錄排程 3a' 在 checker 前就跑它。
  `scripts/license_adapter.py` 另加 `sync_tables`（排程依證據包重排程式表）與 `PAGE_NOTE`（3b 放行程式區塊標記、SHOW 句、NONE_LINE、PART_NOTE）。以前排程只靠 license_labels（只有 Valid）改狀態格，Withdrawn／Refused 等變更進不了表（sufentanil KemSu 停在「Opinion under re-examination」，EMA 已 Refused，這次跟著重排）。
- 2026-11-24 量測（公開藥物頁 560 頁、data-20261116-124723）：程式認得的張數句 49 句（39 頁），40 句與事實一致、4 句是表格顯示／點名子集；跟事實矛盾 5 頁 7 句以 `eu-lic-20261124-*` 更正
  （ivabradine 3 句「All five … valid」「no EU authorization … is currently valid」→ 6 張中 Ivabradine JensonR Withdrawn；tacrolimus「All five」→ Protopy Withdrawn；empagliflozin「1 authorization, a single-ingredient product」→ Jardiance 單方、Synjardy／Glyxambi 複方；levodopa「one authorization」→ 7 張、單方只有 Inbrija；doxorubicin「Both」→ 4 張皆 liposomal），更正文字不寫張數、指向程式表。程式改寫 0 句（現有句子都已一致），待查 0 句。
- 查核紀錄 note 裡 `reviews_from_edits.py` 寫死的「The EMA data list N EU marketing authorisations for this drug, M current; …」443 筆同 id 重發改成不寫數字（前版存 history；例 abacavir 寫 4 current，事實已是 4 張中 3 張有效）；`reviews_from_edits.figures()` 改成不寫數字。
- 另寫的寬偵測（同句有許可字樣與數字／全稱／否定、跟事實層任一讀法不符）全量掃公開頁：改前 33 句、改後 30 句，剩下都是點名子集（aflibercept、amlodipine、memantine、olanzapine、trastuzumab 的「N further authorisations (…)」，數字＝列舉品名數）、作用機轉節錄或適應症句裡的其他數字、known-use 的「licence in another country」、lidocaine「the only authorised product」（2 張中 1 張有效，成立）。checker 全量前後都是非 0 7 頁（P1／P3，跟許可證無關）；gate exit 0。
- 母目錄 `.claude/license_labels/EuTxGNN.json` 只有 Valid；程式表還會寫 Withdrawn、Lapsed、Expired、Revoked、Refused（EMA 原文），要加進 labels（對應 cancelled）才不會被排程列成 unsynced（本站不改母目錄，已回報）。

## 缺市場段落／段落沒有表的公開頁補程式表（2026-11-24 第三輪）

用戶 2026-11-24 決定（比照 JpTxGNN 第二輪 `add_section`）：公開頁（非 noindex、非轉址）證據包有 EMA 集中許可，卻整頁沒有「## EU Market Information」、或段落在而表不在的，由 `scripts/sync_license_tables.py` 補程式表：
整頁沒有段落的，`add_section` 在「## Safety Considerations」之前（沒有就結論、查核紀錄、免責聲明段之前；查核紀錄段標題在 review log 區塊裡時放在區塊之前）補段落；段落沒有表的，程式區塊放在段落開頭。noindex 頁、沒有紀錄的頁照舊不補。
gate（`src/eutxgnn/regulatory/licenses.py` 第 5 項）擋「公開頁快照有程式表列，卻沒有市場段落或段落沒有程式表」；`PAGE_NOTE`（adapter 用同一份）放行新標題行。
2026-11-24 全量量測：整頁沒有段落 11 頁（acetylsalicylic_acid、adalimumab、caspofungin、ganirelix、guanfacine、insulin_glulisine、lasmiditan、lomitapide、lonoctocog_alfa、loxapine、pegvaliase）、段落沒有表 2 頁（dantrolene、galcanezumab），共 13 頁補上；
正文「表另由程式補上」的說明句 2 句以 `eu-lic-20261124c-*` 刪除；其他頁正文沒有跟新表矛盾的句子。checker 前後都是 0、gate exit 0。

## 另一個酯的誤收排除、新集中許可補收接進每週排程（2026-11-25 第五輪）

用戶 2026-11-25 決定（第五輪第 1、2 條）：
- 1. 誤收排除：`scripts/rebuild_licenses_by_ingredient.py` 的 base() 把鹽類與酯類字樣一起拿掉（SALT 含 furoate、propionate），fluticasone furoate 與 fluticasone propionate 被當成同一成分、互相收進對方的證據包。
  比照 CHTxGNN 第三輪：規則表 `config/bundle_record_exclusions.json`（每條附 reason、basis）＋`src/eutxgnn/regulatory/record_exclusions.py`（成分欄以「;」分隔，有一段符合 family、沒有一段符合 keep 就排除）＋`scripts/exclude_mismatched_records.py`（移到 tfda.excluded_records，附 excluded、excluded_reason、excluded_basis，total_matches 扣掉，可重複執行）；
  rebuild（抽出 index／match_ids／make_record 共用）、`collectors/eufda.py` 照同一份規則不收；`.github/workflows/license-refresh.yml` 在 license_refresh 前先跑。
  移出 11 筆、2 個證據包（都是公開頁）：fluticasone_furoate 的 4 筆 propionate 複方（Seffalair、Aerivio、Airexar、BroPair Spiromax）、fluticasone_propionate 的 7 筆 furoate（Avamys、Alisade、Relvar、Revinty、Trelegy、Elebrato、Temybric Ellipta；量測報告沒列到這頁）。
  全量找同類：證據包每筆紀錄的成分跟本頁 INN「去鹽類後相同、鹽類／酯字樣不同」的組合全部列出逐組看，另一個酯只有 fluticasone；其餘是同一分子的鹽、溶劑合物或前驅藥（clopidogrel 各種鹽、tenofovir disoproxil 各種鹽、pemetrexed、paliperidone palmitate、abiraterone acetate 等），照收；mometasone 的 EMA 集中許可全是 furoate；量測工具標的 26 組（absent）逐組看過，只有 fluticasone_furoate 3 組 4 筆是錯的（l-lysine_hydrochloride 的 Maapliv 成分欄確有 L-lysine）。
- 2. 新許可補收：`scripts/add_new_ema_licenses.py [--download]`（比照 DkTxGNN 第四輪）照 rebuild 同一套規則（含排除表）重算每個證據包對到的人用集中許可，records／excluded_records／veterinary_records 都沒有的補進 records（只加不刪；source、added；不設上限，同 rebuild；total_matches 同步加），比對落空的證據包不動；license-refresh.yml 在 license_refresh 前以 --download 跑（下載失敗不擋），有補收或排除就照常發新 Release。
  重複計數查驗：用 11-06 重建用的報表跑是 0 筆、證據包 total_matches 全部＝紀錄數，所以不用回填。2026-11-25 報表補 3 筆、3 個證據包：ruxolitinib、ruxolitinib_phosphate＋Ruxolitinib Zentiva（006791）、tofacitinib＋Inijaq（006698），兩張都是 2026-11-12 核准；第二次跑 0 筆。
  量測說的「新 20 筆」其餘 17 筆是 EMA 狀態 Opinion（意見已出、執委會尚未核准，例 Garzulys、Neuzafy、Adcomfo）或 Application withdrawn（從未核准），rebuild 規則本來就不收，核准後每週排程會補進來。
- 頁面：4 頁概覽狀態列／張數列（sync_market_rows）、程式表（build_license_snapshot → sync_license_tables）由程式同步；證據包 local_regulatory 重算 4 個；正文沒有跟新事實矛盾的句子，沒有新查核紀錄；4 頁 last_modified_at 改 2026-11-25。證據包經 data-overlay 推進 Release。
- 驗證：checker 全量前後都是 0、--row-status 0；gate exit 0；apply --check、rewrite_license_counts --check 0；exclude、add 第二次跑都 0 筆；rebuild --dry-run 用新報表對 fluticasone 兩頁不再改（只剩 sufentanil 的 KemSu 006395 變 Refused，照 add-only 規則保留、由狀態欄顯示）。

## 正文寫死的許可證狀態改成不寫死（2026-12-01）

用戶 2026-12-01 決定（DE、ES 試點後，其餘站照同做法分批做）：每週主管機關資料一改某張許可的狀態，正文寫死狀態或張數的句子（「全部有效」「唯一一張已註銷」「N 張中 N 張有效」「沒有註銷」等）就跟新事實矛盾，checker 擋頁、排程失敗；程式張數改寫（count_prose）管不到這類全稱／唯一／在市說法。
- 找法：母目錄 `.claude/status_claim_sim.py <站> <輸出.json>` 模擬「每頁許可證狀態變一張（一張失效，或多一張新許可）」，先套 count_prose、再跑 checker M3，留下會被擋的句子（程式區塊不算）；另寫獨立寬掃（全稱／唯一＋許可＋狀態字樣）逐句讀過。
- 2026-12-01 處理：新紀錄 `eu-lic-20261201s-*` 78 筆、既有紀錄同 id 重發約 6 筆（前版存 history）。只拿掉寫死的狀態與張數，其他事實保留，改成指向概覽表與程式許可證表；待辦與決策理由只拿掉前提，模型預測、證據等級、決策不動。
- 部分收錄頁：逐頁掃過，沒有沒保留語的全稱或寫死張數的狀態句（「至少 N」這類保留句不動）。
- 驗證：同一支模擬重掃 0 句；checker 全量 0、row-status 0；gate 通過；本機排程 exit 0（另註明者除外）；full_check.sh 通過。
- 之後新寫或重產的報告若又出現這類句子，重跑模擬即可找出。
- 2026-12-01 同日（用戶決定）：只講單張許可存在的現在式句子（「is authorised／licensed／marketed in the EU」「The drug is marketed (in this country)」，許可一註銷就不成立，模擬與 checker 抓不到）全量掃公開頁（另寫獨立寬掃逐句讀過），改成現在完成式「has been authorised in the EU」並附「current status: see the Quick Overview and the table under EU Market Information」，市場段落的單句改成站上既有的指向句，結論理由與待辦只拿掉「the drug is marketed」前提；新紀錄 `eu-lic-20261201e-*` 50 筆、既有紀錄同 id 重發 20 筆（前版存 history）。「originally authorised」、「basis of its EU authorisation」這類歷史說法與要求確認現況的待辦不動。duvelisib（1 張已撤回）、nepafenac（寫「已註銷」，實為有效）原本就不成立，一併更正。重掃剩 0 句，模擬 0 句。

## 搜尋索引的原適應症改讀頁面（2026-12-01）

用戶 2026-12-01 決定「全部改讀頁面」（照 TwTxGNN 第七輪、JpTxGNN 51bc129）：搜尋索引 `docs/data/search-index.json` 的 drugs[].original 以前取自證據包（知識圖譜的英文已知適應症，或收錯品項的適應症），跟頁面對不上，SMART App 與站內搜尋顯示的是這個值。
- `scripts/sync_search_index_originals.py`：值＝頁面快速總覽「原適應症」列（列名照母目錄 drug_meta_description.py 的 ORIG_LABEL；原文照抄，只拿掉只有連結的「…PDF」與 markdown）；沒有這列用 front matter description 的「<原適應症標籤>：…」；都沒有＝空字串（SMART 顯示「—」）。截 50 字。母目錄 rebuild_search_index.py 會沿用既有 original，同步後重產不會被改回。
- `scripts/apply_drug_reviews.py`（非 --check）結尾每次跑；`scripts/check_seo_docs.py` 擋索引跟頁面不一致。
- 2026-12-01 套用：560 個藥中 552 個改變（頁面寫「本地資料未記載」的照抄那句；空字串 119 個）。頁面沒有改。

## venetoclax 主預測重審（2026-12-01）

用戶 2026-12-01 指示收掉待查清單非作用機轉的 open 項目（證據監測 issue #882）：venetoclax 報告內文是另一組預測（pregerminal center CLL/SLL）寫的，總覽格註記寫「The L1 level」，跟主預測 Hodgkins lymphoma 與等級格 L5 對不上。不重產報告，依 methodology 重審主預測：
- `eu-rr-20261201-venetoclax-1`（rereview）→ `-1-result`：upgrade L5→L4。依據：venetoclax 對 5 株典型 Hodgkin lymphoma 細胞株有細胞毒性（PMID 33421528，前臨床＝L4）；人體只有一例合併用藥病例報告（PMID 42220531），不到 L3；ClinicalTrials.gov 查無 cHL 試驗（查詢記在 searches）。決策依據原是 CLL 的 Phase 3，對主預測不適用，table_updates 把決策改 Hold。
- 內文講 CLL 亞型的四處（總覽註記、一句話總結、為什麼合理、結論理由）以 `eu-rr-20261201-venetoclax-note-1`～`-4` 加註，模型原文不改；description 等級以 `eu-dl-20261201-venetoclax` 跟著頁首。
- 頁首、parent（Medium Evidence）由 page_format 同步；drug_stats、drugs.json、FHIR MedicationKnowledge、llms、README 由各自程式只對本站重產；搜尋索引只改 venetoclax 一筆的等級（沒跑母目錄 rebuild_search_index.py）。issue #882 未在 GitHub 上處理。
- 證據包：重審查到的 PMID 33421528、42220531 補進 venetoclax 證據包 Hodgkins lymphoma 預測的 pubmed_articles（附 added、source），經 data-overlay（分支 claude/data-overlay-EuTxGNN-venetoclax-rr）推進 Release；本機證據包扣掉這兩篇與 data-20261130-153123 相同。
- checker P4 原本擋下（證據包沒有 Hodgkin lymphoma 的直接研究）：一是證據包沒有這兩篇，二是母目錄 regen_run_20261021.py 的 direct_evidence 把 KG 病名「Hodgkins lymphoma」的核心詞 hodgkins 拿去比、文獻寫 Hodgkin。母 repo 70f1ed5c 在 SYNONYMS 加 Hodgkins lymphoma→Hodgkin('s) lymphoma／disease（排除 non-Hodgkin），30 站證據包量測 Hodgkin 預測 173 筆、29 筆由無變有（bendamustine、idelalisib、venetoclax，標題逐筆看過都是 Hodgkin lymphoma 研究），checker 只在 P4 用到它（只會少擋）；tools/txgnn 已同步。

