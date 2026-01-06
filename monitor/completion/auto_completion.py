from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from dataclasses import dataclass


@dataclass
class CompletionItem:
    """
    补全项数据类
    
    Attributes:
        label: 补全项显示文本
        kind: 补全项类型
        detail: 补全项详细信息
        documentation: 补全项文档
        insert_text: 插入到编辑器的文本
        insert_text_format: 插入文本格式
    """
    label: str
    kind: str = "text"
    detail: str = ""
    documentation: str = ""
    insert_text: str = ""
    insert_text_format: str = "plaintext"


class CompletionProvider(ABC):
    """
    补全提供者抽象基类
    """
    @abstractmethod
    def get_completions(self, context: Dict[str, Any]) -> List[CompletionItem]:
        """
        获取补全项
        
        Args:
            context: 补全上下文，包含以下字段：
                - content: 当前编辑内容
                - position: 当前光标位置 (line, col)
                - language_id: 当前语言标识符
                - file_path: 当前文件路径
                
        Returns:
            List[CompletionItem]: 补全项列表
        """
        pass


class SqlCompletionProvider(CompletionProvider):
    """
    SQL补全提供者
    """
    def __init__(self):
        # SQL关键字补全项
        self.keywords = [
            CompletionItem(label="SELECT", kind="keyword", detail="SQL关键字", documentation="选择数据"),
            CompletionItem(label="INSERT", kind="keyword", detail="SQL关键字", documentation="插入数据"),
            CompletionItem(label="UPDATE", kind="keyword", detail="SQL关键字", documentation="更新数据"),
            CompletionItem(label="DELETE", kind="keyword", detail="SQL关键字", documentation="删除数据"),
            CompletionItem(label="CREATE", kind="keyword", detail="SQL关键字", documentation="创建对象"),
            CompletionItem(label="ALTER", kind="keyword", detail="SQL关键字", documentation="修改对象"),
            CompletionItem(label="DROP", kind="keyword", detail="SQL关键字", documentation="删除对象"),
            CompletionItem(label="TRUNCATE", kind="keyword", detail="SQL关键字", documentation="清空表"),
            CompletionItem(label="FROM", kind="keyword", detail="SQL关键字", documentation="指定数据表"),
            CompletionItem(label="WHERE", kind="keyword", detail="SQL关键字", documentation="筛选条件"),
            CompletionItem(label="GROUP BY", kind="keyword", detail="SQL关键字", documentation="分组"),
            CompletionItem(label="ORDER BY", kind="keyword", detail="SQL关键字", documentation="排序"),
            CompletionItem(label="HAVING", kind="keyword", detail="SQL关键字", documentation="分组筛选"),
            CompletionItem(label="LIMIT", kind="keyword", detail="SQL关键字", documentation="限制结果数量"),
            CompletionItem(label="OFFSET", kind="keyword", detail="SQL关键字", documentation="偏移结果集"),
            CompletionItem(label="JOIN", kind="keyword", detail="SQL关键字", documentation="连接表"),
            CompletionItem(label="INNER JOIN", kind="keyword", detail="SQL关键字", documentation="内连接"),
            CompletionItem(label="LEFT JOIN", kind="keyword", detail="SQL关键字", documentation="左连接"),
            CompletionItem(label="RIGHT JOIN", kind="keyword", detail="SQL关键字", documentation="右连接"),
            CompletionItem(label="FULL JOIN", kind="keyword", detail="SQL关键字", documentation="全连接"),
            CompletionItem(label="CROSS JOIN", kind="keyword", detail="SQL关键字", documentation="交叉连接"),
            CompletionItem(label="ON", kind="keyword", detail="SQL关键字", documentation="连接条件"),
            CompletionItem(label="USING", kind="keyword", detail="SQL关键字", documentation="使用列连接"),
            CompletionItem(label="AND", kind="keyword", detail="SQL关键字", documentation="逻辑与"),
            CompletionItem(label="OR", kind="keyword", detail="SQL关键字", documentation="逻辑或"),
            CompletionItem(label="NOT", kind="keyword", detail="SQL关键字", documentation="逻辑非"),
            CompletionItem(label="IN", kind="keyword", detail="SQL关键字", documentation="包含于"),
            CompletionItem(label="NOT IN", kind="keyword", detail="SQL关键字", documentation="不包含于"),
            CompletionItem(label="BETWEEN", kind="keyword", detail="SQL关键字", documentation="介于"),
            CompletionItem(label="NOT BETWEEN", kind="keyword", detail="SQL关键字", documentation="不介于"),
            CompletionItem(label="LIKE", kind="keyword", detail="SQL关键字", documentation="模糊匹配"),
            CompletionItem(label="NOT LIKE", kind="keyword", detail="SQL关键字", documentation="不模糊匹配"),
            CompletionItem(label="IS NULL", kind="keyword", detail="SQL关键字", documentation="为空"),
            CompletionItem(label="IS NOT NULL", kind="keyword", detail="SQL关键字", documentation="不为空"),
            CompletionItem(label="AS", kind="keyword", detail="SQL关键字", documentation="别名"),
            CompletionItem(label="WITH", kind="keyword", detail="SQL关键字", documentation="公用表表达式"),
            CompletionItem(label="TABLE", kind="keyword", detail="SQL关键字", documentation="表"),
            CompletionItem(label="VIEW", kind="keyword", detail="SQL关键字", documentation="视图"),
            CompletionItem(label="INDEX", kind="keyword", detail="SQL关键字", documentation="索引"),
            CompletionItem(label="CONSTRAINT", kind="keyword", detail="SQL关键字", documentation="约束"),
            CompletionItem(label="PRIMARY KEY", kind="keyword", detail="SQL关键字", documentation="主键"),
            CompletionItem(label="FOREIGN KEY", kind="keyword", detail="SQL关键字", documentation="外键"),
            CompletionItem(label="UNIQUE", kind="keyword", detail="SQL关键字", documentation="唯一约束"),
            CompletionItem(label="NOT NULL", kind="keyword", detail="SQL关键字", documentation="非空约束"),
            CompletionItem(label="DEFAULT", kind="keyword", detail="SQL关键字", documentation="默认值"),
            CompletionItem(label="CHECK", kind="keyword", detail="SQL关键字", documentation="检查约束"),
            CompletionItem(label="REFERENCES", kind="keyword", detail="SQL关键字", documentation="引用"),
            CompletionItem(label="VALUES", kind="keyword", detail="SQL关键字", documentation="值列表"),
            CompletionItem(label="SET", kind="keyword", detail="SQL关键字", documentation="设置值"),
            CompletionItem(label="DISTINCT", kind="keyword", detail="SQL关键字", documentation="去重"),
            CompletionItem(label="ALL", kind="keyword", detail="SQL关键字", documentation="所有"),
            CompletionItem(label="ANY", kind="keyword", detail="SQL关键字", documentation="任何"),
            CompletionItem(label="SOME", kind="keyword", detail="SQL关键字", documentation="某些"),
            CompletionItem(label="EXISTS", kind="keyword", detail="SQL关键字", documentation="存在"),
            CompletionItem(label="NOT EXISTS", kind="keyword", detail="SQL关键字", documentation="不存在"),
        ]
        
        # SQL函数补全项
        self.functions = [
            CompletionItem(label="COUNT()", kind="function", detail="SQL函数", documentation="统计行数", insert_text="COUNT($0)"),
            CompletionItem(label="SUM()", kind="function", detail="SQL函数", documentation="求和", insert_text="SUM($0)"),
            CompletionItem(label="AVG()", kind="function", detail="SQL函数", documentation="平均值", insert_text="AVG($0)"),
            CompletionItem(label="MIN()", kind="function", detail="SQL函数", documentation="最小值", insert_text="MIN($0)"),
            CompletionItem(label="MAX()", kind="function", detail="SQL函数", documentation="最大值", insert_text="MAX($0)"),
            CompletionItem(label="DISTINCT", kind="function", detail="SQL函数", documentation="去重", insert_text="DISTINCT $0"),
            CompletionItem(label="UPPER()", kind="function", detail="SQL函数", documentation="转大写", insert_text="UPPER($0)"),
            CompletionItem(label="LOWER()", kind="function", detail="SQL函数", documentation="转小写", insert_text="LOWER($0)"),
            CompletionItem(label="TRIM()", kind="function", detail="SQL函数", documentation="去除空格", insert_text="TRIM($0)"),
            CompletionItem(label="LTRIM()", kind="function", detail="SQL函数", documentation="去除左空格", insert_text="LTRIM($0)"),
            CompletionItem(label="RTRIM()", kind="function", detail="SQL函数", documentation="去除右空格", insert_text="RTRIM($0)"),
            CompletionItem(label="LENGTH()", kind="function", detail="SQL函数", documentation="字符串长度", insert_text="LENGTH($0)"),
            CompletionItem(label="SUBSTRING()", kind="function", detail="SQL函数", documentation="子字符串", insert_text="SUBSTRING($0)"),
            CompletionItem(label="CONCAT()", kind="function", detail="SQL函数", documentation="字符串拼接", insert_text="CONCAT($0)"),
            CompletionItem(label="CAST()", kind="function", detail="SQL函数", documentation="类型转换", insert_text="CAST($0 AS )"),
            CompletionItem(label="CONVERT()", kind="function", detail="SQL函数", documentation="类型转换", insert_text="CONVERT($0, )"),
            CompletionItem(label="DATE()", kind="function", detail="SQL函数", documentation="获取日期", insert_text="DATE($0)"),
            CompletionItem(label="TIME()", kind="function", detail="SQL函数", documentation="获取时间", insert_text="TIME($0)"),
            CompletionItem(label="DATETIME()", kind="function", detail="SQL函数", documentation="获取日期时间", insert_text="DATETIME($0)"),
            CompletionItem(label="NOW()", kind="function", detail="SQL函数", documentation="当前日期时间", insert_text="NOW()"),
            CompletionItem(label="CURRENT_DATE()", kind="function", detail="SQL函数", documentation="当前日期", insert_text="CURRENT_DATE()"),
            CompletionItem(label="CURRENT_TIME()", kind="function", detail="SQL函数", documentation="当前时间", insert_text="CURRENT_TIME()"),
            CompletionItem(label="YEAR()", kind="function", detail="SQL函数", documentation="获取年份", insert_text="YEAR($0)"),
            CompletionItem(label="MONTH()", kind="function", detail="SQL函数", documentation="获取月份", insert_text="MONTH($0)"),
            CompletionItem(label="DAY()", kind="function", detail="SQL函数", documentation="获取日", insert_text="DAY($0)"),
            CompletionItem(label="HOUR()", kind="function", detail="SQL函数", documentation="获取小时", insert_text="HOUR($0)"),
            CompletionItem(label="MINUTE()", kind="function", detail="SQL函数", documentation="获取分钟", insert_text="MINUTE($0)"),
            CompletionItem(label="SECOND()", kind="function", detail="SQL函数", documentation="获取秒", insert_text="SECOND($0)"),
            CompletionItem(label="ROUND()", kind="function", detail="SQL函数", documentation="四舍五入", insert_text="ROUND($0, )"),
            CompletionItem(label="CEIL()", kind="function", detail="SQL函数", documentation="向上取整", insert_text="CEIL($0)"),
            CompletionItem(label="CEILING()", kind="function", detail="SQL函数", documentation="向上取整", insert_text="CEILING($0)"),
            CompletionItem(label="FLOOR()", kind="function", detail="SQL函数", documentation="向下取整", insert_text="FLOOR($0)"),
            CompletionItem(label="ABS()", kind="function", detail="SQL函数", documentation="绝对值", insert_text="ABS($0)"),
            CompletionItem(label="SQRT()", kind="function", detail="SQL函数", documentation="平方根", insert_text="SQRT($0)"),
            CompletionItem(label="POWER()", kind="function", detail="SQL函数", documentation="幂运算", insert_text="POWER($0, )"),
            CompletionItem(label="MOD()", kind="function", detail="SQL函数", documentation="取模", insert_text="MOD($0, )"),
            CompletionItem(label="RAND()", kind="function", detail="SQL函数", documentation="随机数", insert_text="RAND()"),
            CompletionItem(label="IFNULL()", kind="function", detail="SQL函数", documentation="替换NULL", insert_text="IFNULL($0, )"),
            CompletionItem(label="COALESCE()", kind="function", detail="SQL函数", documentation="返回第一个非NULL值", insert_text="COALESCE($0)"),
            CompletionItem(label="NULLIF()", kind="function", detail="SQL函数", documentation="比较两个值，相等返回NULL", insert_text="NULLIF($0, )"),
            CompletionItem(label="IF()", kind="function", detail="SQL函数", documentation="条件判断", insert_text="IF($0, , )"),
            CompletionItem(label="CASE", kind="function", detail="SQL函数", documentation="条件分支", insert_text="CASE\n    WHEN $0 THEN\n    ELSE\nEND"),
            CompletionItem(label="DATE_FORMAT()", kind="function", detail="SQL函数", documentation="日期格式化", insert_text="DATE_FORMAT($0, )"),
            CompletionItem(label="STR_TO_DATE()", kind="function", detail="SQL函数", documentation="字符串转日期", insert_text="STR_TO_DATE($0, )"),
            CompletionItem(label="INET_ATON()", kind="function", detail="SQL函数", documentation="IP地址转数字", insert_text="INET_ATON($0)"),
            CompletionItem(label="INET_NTOA()", kind="function", detail="SQL函数", documentation="数字转IP地址", insert_text="INET_NTOA($0)"),
        ]
    
    def get_completions(self, context: Dict[str, Any]) -> List[CompletionItem]:
        content = context.get("content", "")
        position = context.get("position", (0, 0))
        line = position[0]
        col = position[1]
        
        # 获取当前行文本
        lines = content.split("\n")
        if line >= len(lines):
            current_line = ""
        else:
            current_line = lines[line][:col]
        
        # 提取当前输入的单词
        word = self._get_current_word(current_line)
        
        # 获取所有补全项
        all_completions = self.keywords + self.functions
        
        # 过滤匹配的补全项
        filtered_completions = [
            item for item in all_completions 
            if item.label.lower().startswith(word.lower())
        ]
        
        # 设置插入文本（如果未指定）
        for item in filtered_completions:
            if not item.insert_text:
                item.insert_text = item.label
        
        return filtered_completions
    
    def _get_current_word(self, line: str) -> str:
        """
        从行文本中获取当前光标位置的单词
        
        Args:
            line: 当前行文本
            
        Returns:
            str: 当前单词
        """
        # 从光标位置向前查找单词边界
        word = ""
        for char in reversed(line):
            if char.isalnum() or char in "_(":
                word = char + word
            else:
                break
        return word


class PlainTextCompletionProvider(CompletionProvider):
    """
    纯文本补全提供者（不提供补全）
    """
    def get_completions(self, context: Dict[str, Any]) -> List[CompletionItem]:
        return []


class PythonCompletionProvider(CompletionProvider):
    """
    Python补全提供者（基础版）
    """
    def __init__(self):
        # Python关键字补全项
        self.keywords = [
            CompletionItem(label="def", kind="keyword", detail="Python关键字", documentation="定义函数"),
            CompletionItem(label="class", kind="keyword", detail="Python关键字", documentation="定义类"),
            CompletionItem(label="if", kind="keyword", detail="Python关键字", documentation="条件判断"),
            CompletionItem(label="elif", kind="keyword", detail="Python关键字", documentation="else if条件"),
            CompletionItem(label="else", kind="keyword", detail="Python关键字", documentation="否则条件"),
            CompletionItem(label="for", kind="keyword", detail="Python关键字", documentation="for循环"),
            CompletionItem(label="while", kind="keyword", detail="Python关键字", documentation="while循环"),
            CompletionItem(label="import", kind="keyword", detail="Python关键字", documentation="导入模块"),
            CompletionItem(label="from", kind="keyword", detail="Python关键字", documentation="从模块导入"),
            CompletionItem(label="return", kind="keyword", detail="Python关键字", documentation="返回值"),
            CompletionItem(label="yield", kind="keyword", detail="Python关键字", documentation="生成器返回"),
            CompletionItem(label="try", kind="keyword", detail="Python关键字", documentation="异常处理"),
            CompletionItem(label="except", kind="keyword", detail="Python关键字", documentation="捕获异常"),
            CompletionItem(label="finally", kind="keyword", detail="Python关键字", documentation="最终执行"),
            CompletionItem(label="with", kind="keyword", detail="Python关键字", documentation="上下文管理器"),
            CompletionItem(label="as", kind="keyword", detail="Python关键字", documentation="别名"),
            CompletionItem(label="pass", kind="keyword", detail="Python关键字", documentation="空语句"),
            CompletionItem(label="break", kind="keyword", detail="Python关键字", documentation="中断循环"),
            CompletionItem(label="continue", kind="keyword", detail="Python关键字", documentation="继续循环"),
            CompletionItem(label="True", kind="keyword", detail="Python关键字", documentation="布尔值真"),
            CompletionItem(label="False", kind="keyword", detail="Python关键字", documentation="布尔值假"),
            CompletionItem(label="None", kind="keyword", detail="Python关键字", documentation="空值"),
        ]
        
        # Python内置函数补全项
        self.builtin_functions = [
            CompletionItem(label="print()", kind="function", detail="内置函数", documentation="打印输出", insert_text="print($0)"),
            CompletionItem(label="len()", kind="function", detail="内置函数", documentation="获取长度", insert_text="len($0)"),
            CompletionItem(label="range()", kind="function", detail="内置函数", documentation="生成范围", insert_text="range($0)"),
            CompletionItem(label="str()", kind="function", detail="内置函数", documentation="转换为字符串", insert_text="str($0)"),
            CompletionItem(label="int()", kind="function", detail="内置函数", documentation="转换为整数", insert_text="int($0)"),
            CompletionItem(label="float()", kind="function", detail="内置函数", documentation="转换为浮点数", insert_text="float($0)"),
            CompletionItem(label="list()", kind="function", detail="内置函数", documentation="转换为列表", insert_text="list($0)"),
            CompletionItem(label="dict()", kind="function", detail="内置函数", documentation="转换为字典", insert_text="dict($0)"),
            CompletionItem(label="set()", kind="function", detail="内置函数", documentation="转换为集合", insert_text="set($0)"),
            CompletionItem(label="tuple()", kind="function", detail="内置函数", documentation="转换为元组", insert_text="tuple($0)"),
            CompletionItem(label="input()", kind="function", detail="内置函数", documentation="获取输入", insert_text="input($0)"),
            CompletionItem(label="open()", kind="function", detail="内置函数", documentation="打开文件", insert_text="open($0)"),
            CompletionItem(label="abs()", kind="function", detail="内置函数", documentation="绝对值", insert_text="abs($0)"),
            CompletionItem(label="max()", kind="function", detail="内置函数", documentation="最大值", insert_text="max($0)"),
            CompletionItem(label="min()", kind="function", detail="内置函数", documentation="最小值", insert_text="min($0)"),
            CompletionItem(label="sum()", kind="function", detail="内置函数", documentation="求和", insert_text="sum($0)"),
        ]
    
    def get_completions(self, context: Dict[str, Any]) -> List[CompletionItem]:
        content = context.get("content", "")
        position = context.get("position", (0, 0))
        line = position[0]
        col = position[1]
        
        # 获取当前行文本
        lines = content.split("\n")
        if line >= len(lines):
            current_line = ""
        else:
            current_line = lines[line][:col]
        
        # 提取当前输入的单词
        word = self._get_current_word(current_line)
        
        # 获取所有补全项
        all_completions = self.keywords + self.builtin_functions
        
        # 过滤匹配的补全项
        filtered_completions = [
            item for item in all_completions 
            if item.label.lower().startswith(word.lower())
        ]
        
        # 设置插入文本（如果未指定）
        for item in filtered_completions:
            if not item.insert_text:
                item.insert_text = item.label
        
        return filtered_completions
    
    def _get_current_word(self, line: str) -> str:
        """
        从行文本中获取当前光标位置的单词
        
        Args:
            line: 当前行文本
            
        Returns:
            str: 当前单词
        """
        # 从光标位置向前查找单词边界
        word = ""
        for char in reversed(line):
            if char.isalnum() or char == "_":
                word = char + word
            else:
                break
        return word


class CompletionManager:
    """
    补全管理器，负责管理不同语言的补全提供者
    """
    def __init__(self):
        self.providers: Dict[str, CompletionProvider] = {
            "sql": SqlCompletionProvider(),
            "python": PythonCompletionProvider(),
            "plaintext": PlainTextCompletionProvider()
        }
        self.lsp_client = None
    
    def register_provider(self, language_id: str, provider: CompletionProvider):
        """
        注册补全提供者
        
        Args:
            language_id: 语言标识符
            provider: 补全提供者实例
        """
        self.providers[language_id] = provider
    
    def set_lsp_client(self, lsp_client):
        """
        设置LSP客户端，用于集成LSP补全功能
        
        Args:
            lsp_client: LSP客户端实例
        """
        self.lsp_client = lsp_client
    
    def get_completions(self, context: Dict[str, Any]) -> List[CompletionItem]:
        """
        获取补全项
        
        Args:
            context: 补全上下文
            
        Returns:
            List[CompletionItem]: 补全项列表
        """
        language_id = context.get("language_id", "plaintext")
        
        # 优先使用LSP补全（如果可用）
        if self.lsp_client:
            file_path = context.get("file_path")
            position = context.get("position")
            
            if file_path and position:
                lsp_completions = self.lsp_client.get_completions(
                    file_path, position[0], position[1]
                )
                
                if lsp_completions:
                    # 转换LSP补全项为本地补全项格式
                    return self._convert_lsp_completions(lsp_completions)
        
        # 使用本地补全提供者
        if language_id in self.providers:
            return self.providers[language_id].get_completions(context)
        
        # 默认返回空列表
        return []
    
    def _convert_lsp_completions(self, lsp_completions: List[Any]) -> List[CompletionItem]:
        """
        将LSP补全项转换为本地补全项格式
        
        Args:
            lsp_completions: LSP补全项列表
            
        Returns:
            List[CompletionItem]: 本地补全项列表
        """
        local_completions = []
        
        for item in lsp_completions:
            label = item.get("label", "")
            kind = self._get_completion_kind(item.get("kind", 0))
            detail = item.get("detail", "")
            documentation = self._get_documentation(item.get("documentation"))
            insert_text = item.get("insertText", label)
            insert_text_format = "snippet" if item.get("insertTextFormat") == 2 else "plaintext"
            
            completion_item = CompletionItem(
                label=label,
                kind=kind,
                detail=detail,
                documentation=documentation,
                insert_text=insert_text,
                insert_text_format=insert_text_format
            )
            
            local_completions.append(completion_item)
        
        return local_completions
    
    def _get_completion_kind(self, kind: int) -> str:
        """
        将LSP补全项类型转换为本地类型
        
        Args:
            kind: LSP补全项类型
            
        Returns:
            str: 本地补全项类型
        """
        kind_map = {
            1: "text",
            2: "method",
            3: "function",
            4: "constructor",
            5: "field",
            6: "variable",
            7: "class",
            8: "interface",
            9: "module",
            10: "property",
            11: "unit",
            12: "value",
            13: "enum",
            14: "keyword",
            15: "snippet",
            16: "color",
            17: "file",
            18: "reference",
            19: "folder",
            20: "enum-member",
            21: "constant",
            22: "struct",
            23: "event",
            24: "operator",
            25: "type-parameter"
        }
        
        return kind_map.get(kind, "text")
    
    def _get_documentation(self, documentation: Any) -> str:
        """
        从LSP文档对象中提取文档字符串
        
        Args:
            documentation: LSP文档对象
            
        Returns:
            str: 文档字符串
        """
        if isinstance(documentation, str):
            return documentation
        elif isinstance(documentation, dict):
            return documentation.get("value", "")
        return ""


# 创建全局补全管理器实例
completion_manager = CompletionManager()