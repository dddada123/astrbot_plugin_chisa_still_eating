import os
import re
import json
import random
from collections import deque

class FoodDataManager:
    def __init__(self, config):
        self.config = config
        try:
            from astrbot.core.utils.astrbot_path import get_astrbot_data_path
            base_data_path = get_astrbot_data_path()
        except ImportError:
            base_data_path = "data"
        self.data_dir = os.path.abspath(os.path.join(base_data_path, "plugin_data", "astrbot_plugin_chisa_still_eating"))
        self.history_path = os.path.join(self.data_dir, "group_history.json")
        self.history_limit = max(0, int(self.config.get("history_limit", 30) or 0))
        self.kw_cooldown_count = max(0, int(self.config.get("keyword_cooldown_count", 10) or 0))
        self.track_maxlen = max(self.history_limit, self.kw_cooldown_count)
        self.group_history = {}
        self._load_history_cache()

    def _get_limits(self):
        try:
            history_limit = max(0, int(self.config.get("history_limit", 30) or 0))
        except (TypeError, ValueError):
            history_limit = 30
        try:
            kw_cooldown_count = max(0, int(self.config.get("keyword_cooldown_count", 10) or 0))
        except (TypeError, ValueError):
            kw_cooldown_count = 10
        return history_limit, kw_cooldown_count, max(history_limit, kw_cooldown_count)

    def _load_history_cache(self):
        if os.path.exists(self.history_path):
            try:
                with open(self.history_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    for gid, lst in data.items():
                        if isinstance(lst, list):
                            self.group_history[gid] = deque(lst, maxlen=self.track_maxlen)
            except Exception:
                self.group_history = {}

    def _save_history_cache(self):
        try:
            os.makedirs(os.path.dirname(self.history_path), exist_ok=True)
            export = {gid: list(deq) for gid, deq in self.group_history.items()}
            with open(self.history_path, "w", encoding="utf-8") as f:
                json.dump(export, f, ensure_ascii=False, indent=4)
        except Exception:
            pass

    def _extract_cooldown_keywords(self, raw_name: str) -> set:
        """从菜名中提取需要进入冷却的关键词（自定义词表 + 可选分隔符品牌前缀）"""
        if not raw_name:
            return set()
        extracted = set()
        lower_name = raw_name.lower()

        custom_kws = self.config.get("cooldown_keywords", [])
        if isinstance(custom_kws, str):
            custom_kws = [custom_kws]
        for kw in custom_kws or []:
            kw_clean = str(kw).strip().lower()
            if kw_clean and kw_clean in lower_name:
                extracted.add(kw_clean)

        if self.config.get("auto_prefix_cooldown", True):
            parts = re.split(r"[-—–_：:/｜|]", raw_name.strip(), maxsplit=1)
            if len(parts) == 2:
                prefix = parts[0].strip()
                if len(prefix) >= 2:
                    extracted.add(prefix.lower())

        return extracted

    def filter_and_pick(self, group_id: str, full_pool: list, active_wv: str, category: str = "food"):
        if not full_pool: return None
        mode_loyal = self.config.get("mode_loyal", False)
        mode_roller = self.config.get("mode_roller", False)
        mode_normie = self.config.get("mode_normie", False)

        filtered_pool = []
        for item in full_pool:
            wv = item["wv"]
            if mode_normie:
                if wv == "common": filtered_pool.append(item)
                continue
            if mode_roller and wv == "common":
                continue
            if mode_loyal and wv != "common" and wv != active_wv:
                continue
            filtered_pool.append(item)

        if not filtered_pool: filtered_pool = full_pool

        # 动态捕捉 WebUI 最新的 history_limit 与 keyword_cooldown_count 变化并平滑重构容量
        history_limit, kw_cooldown_count, track_maxlen = self._get_limits()
        if track_maxlen != self.track_maxlen or history_limit != self.history_limit or kw_cooldown_count != self.kw_cooldown_count:
            self.history_limit = history_limit
            self.kw_cooldown_count = kw_cooldown_count
            self.track_maxlen = track_maxlen
            for gid in list(self.group_history.keys()):
                self.group_history[gid] = deque(list(self.group_history[gid]), maxlen=self.track_maxlen)

        history_key = f"{group_id}:{category}"
        if history_key not in self.group_history:
            self.group_history[history_key] = deque(maxlen=self.track_maxlen)
        history = self.group_history[history_key]
        history_list = list(history)

        recent_exact = set(history_list[-history_limit:]) if history_limit > 0 else set()
        active_blocked_kws = set()
        if kw_cooldown_count > 0 and history_list:
            for past_name in history_list[-kw_cooldown_count:]:
                active_blocked_kws.update(self._extract_cooldown_keywords(past_name))

        def _is_kw_blocked(item_name: str) -> bool:
            if not active_blocked_kws:
                return False
            lower_name = item_name.lower()
            return any(kw in lower_name for kw in active_blocked_kws)

        # 3 级降级过滤：单品防重复 + 关键词冷却 -> 仅单品防重复 -> 全量兜底
        level1_pool = [
            i for i in filtered_pool
            if i["raw_name"] not in recent_exact and not _is_kw_blocked(i["raw_name"])
        ]
        if level1_pool:
            final_pool = level1_pool
        else:
            level2_pool = [i for i in filtered_pool if i["raw_name"] not in recent_exact]
            final_pool = level2_pool if level2_pool else filtered_pool
        
        # 按世界分组进行概率抽签
        world_groups = {}
        for item in final_pool:
            wv = item["wv"]
            if wv not in world_groups:
                world_groups[wv] = []
            world_groups[wv].append(item)
            
        available_worlds = list(world_groups.keys())
        
        # 权重映射
        weight_config = {
            "common": self.config.get("weight_3d", 70),
            "world1": self.config.get("weight_w1", 20),
            "world2": self.config.get("weight_w2", 5),
            "world3": self.config.get("weight_w3", 5),
            "world4": self.config.get("weight_w4", 0),
            "world5": self.config.get("weight_w5", 0)
        }
        
        # 计算有效权重
        weights = [weight_config.get(w, 10) for w in available_worlds]
        
        # 若所有可选项权重全为 0 或非法，降级为均等概率
        total_weight = sum(weights)
        if total_weight <= 0:
            weights = [1] * len(available_worlds)
            
        chosen_world = random.choices(available_worlds, weights=weights, k=1)[0]
        picked = random.choice(world_groups[chosen_world])

        # 仅在总追踪窗口大于 0 时记录记忆
        if self.track_maxlen > 0:
            history.append(picked["raw_name"])
            self._save_history_cache()
            
        return picked

    def fetch_egg_text(self, char_name: str) -> str:
        vault = {
            "千咲": ["……但是被千咲吃光了！", "……千咲甚至连盘子都舔得发亮！"],
            "派蒙": ["……但是派蒙一不留神吃光了。", "……惹得派蒙在旁边心满意足地打了个饱嗝。"],
            "达妮娅": ["……达妮娅表示在残星会没吃过这么好的。", "……达妮娅顺手连锅带灶一起端回了残星会本部，并成为了人类。"]
        }
        pool = vault.get(char_name, [f"……但是被{char_name}吃光了。"])
        return random.choice(pool)








