import re
from abc import ABC, abstractmethod
from typing import List, Tuple, Dict, Any


class Token:
    """
    语法标记类
    
    Attributes:
        text: 标记文本
        type: 标记类型
    """
    def __init__(self, text: str, token_type: str):
        self.text = text
        self.type = token_type


class SyntaxHighlighter(ABC):
    """
    语法高亮器抽象基类
    """
    @abstractmethod
    def highlight(self, content: str) -> List[List[Token]]:
        """
        对内容进行语法高亮
        
        Args:
            content: 要高亮的内容
            
        Returns:
            List[List[Token]]: 按行组织的标记列表
        """
        pass


class SqlSyntaxHighlighter(SyntaxHighlighter):
    """
    SQL语法高亮器
    """
    def __init__(self):
        # SQL关键字
        self.keywords = {
            # 数据定义语言
            'CREATE', 'ALTER', 'DROP', 'TRUNCATE', 'RENAME',
            # 数据操作语言
            'SELECT', 'INSERT', 'UPDATE', 'DELETE', 'MERGE', 'CALL',
            # 数据查询语言
            'FROM', 'WHERE', 'GROUP', 'BY', 'HAVING', 'ORDER', 'LIMIT', 'OFFSET',
            # 连接
            'INNER', 'LEFT', 'RIGHT', 'FULL', 'CROSS', 'JOIN', 'ON', 'USING',
            # 条件
            'AND', 'OR', 'NOT', 'IN', 'BETWEEN', 'LIKE', 'IS', 'NULL', 'EXISTS',
            # 集合操作
            'UNION', 'INTERSECT', 'EXCEPT', 'ALL',
            # 函数
            'COUNT', 'SUM', 'AVG', 'MIN', 'MAX', 'DISTINCT', 'UPPER', 'LOWER',
            'TRIM', 'LTRIM', 'RTRIM', 'LENGTH', 'SUBSTRING', 'CONCAT', 'CAST', 'CONVERT',
            # 日期时间函数
            'DATE', 'TIME', 'DATETIME', 'NOW', 'CURRENT_DATE', 'CURRENT_TIME',
            'YEAR', 'MONTH', 'DAY', 'HOUR', 'MINUTE', 'SECOND',
            'DATE_FORMAT', 'STR_TO_DATE',
            # 数学函数
            'ROUND', 'CEIL', 'CEILING', 'FLOOR', 'ABS', 'SQRT', 'POWER', 'MOD', 'RAND',
            # 条件函数
            'IFNULL', 'COALESCE', 'NULLIF', 'IF', 'CASE', 'WHEN', 'THEN', 'ELSE', 'END',
            # 其他
            'AS', 'WITH', 'OVER', 'PARTITION', 'BY', 'ASC', 'DESC', 'TABLE', 'VIEW', 'INDEX',
            'CONSTRAINT', 'PRIMARY', 'FOREIGN', 'KEY', 'UNIQUE', 'DEFAULT', 'CHECK', 'REFERENCES',
            'VALUES', 'SET', 'TRUE', 'FALSE', 'INTO', 'OUTER', 'NATURAL'
        }
        
        # SQL函数列表
        self.functions = {
            'COUNT', 'SUM', 'AVG', 'MIN', 'MAX', 'DISTINCT', 'UPPER', 'LOWER',
            'TRIM', 'LTRIM', 'RTRIM', 'LENGTH', 'SUBSTRING', 'CONCAT', 'CAST', 'CONVERT',
            'DATE', 'TIME', 'DATETIME', 'NOW', 'CURRENT_DATE', 'CURRENT_TIME',
            'YEAR', 'MONTH', 'DAY', 'HOUR', 'MINUTE', 'SECOND',
            'ROUND', 'CEIL', 'CEILING', 'FLOOR', 'ABS', 'SQRT', 'POWER', 'MOD', 'RAND',
            'IFNULL', 'COALESCE', 'NULLIF', 'IF', 'DATE_FORMAT', 'STR_TO_DATE',
            'INET_ATON', 'INET_NTOA'
        }
        
        # SQL数据类型
        self.data_types = {
            'INT', 'INTEGER', 'BIGINT', 'SMALLINT', 'TINYINT', 'MEDIUMINT',
            'FLOAT', 'DOUBLE', 'DECIMAL', 'NUMERIC', 'REAL',
            'CHAR', 'VARCHAR', 'TEXT', 'BLOB', 'BINARY', 'VARBINARY',
            'DATE', 'TIME', 'DATETIME', 'TIMESTAMP', 'YEAR',
            'BOOLEAN', 'BOOL', 'JSON', 'ENUM', 'SET'
        }
        
        # 正则表达式模式
        self.patterns = [
            # 单行注释
            (r'--.*$', 'comment'),
            # 多行注释
            (r'/\*.*?\*/', 'comment', re.DOTALL),
            # 字符串
            (r"'[^']*'", 'string'),
            (r'"[^"]*"', 'string'),
            # 数字
            (r'\b\d+\.?\d*\b', 'number'),
            # 数据类型
            (r'\b(' + '|'.join(self.data_types) + r')\b', 'type', re.IGNORECASE),
            # 函数调用 (后面跟括号)
            (r'\b([A-Za-z_][A-Za-z0-9_]*)(?=\s*\()', 'function'),
            # 关键字
            (r'\b(' + '|'.join(self.keywords) + r')\b', 'keyword', re.IGNORECASE),
            # 运算符
            (r'[=<>!+\-*/%&|^~]', 'operator'),
            # 括号
            (r'[()\[\]{}]', 'bracket'),
            # 标点符号
            (r'[;,.:]', 'punctuation')
        ]
    
    def highlight(self, content: str) -> List[List[Token]]:
        lines = content.split('\n')
        highlighted_lines = []
        
        for line in lines:
            tokens = self._tokenize_line(line)
            highlighted_lines.append(tokens)
        
        return highlighted_lines
    
    def _tokenize_line(self, line: str) -> List[Token]:
        """
        对单行内容进行标记化
        
        Args:
            line: 单行内容
            
        Returns:
            List[Token]: 标记列表
        """
        tokens = []
        position = 0
        length = len(line)
        
        while position < length:
            match = None
            best_pattern = None
            best_token_type = None
            best_match_start = position
            best_match_length = 0
            
            # 查找所有匹配的模式
            for pattern, token_type, *flags in self.patterns:
                compiled_pattern = re.compile(pattern, *flags)
                match = compiled_pattern.search(line, position)
                
                if match:
                    match_start, match_end = match.span()
                    match_length = match_end - match_start
                    
                    # 选择最早匹配且最长的模式
                    if match_start < best_match_start or \
                       (match_start == best_match_start and match_length > best_match_length):
                        best_match_start = match_start
                        best_match_length = match_length
                        best_pattern = pattern
                        best_token_type = token_type
            
            # 处理普通文本（未匹配部分）
            if best_match_start > position:
                tokens.append(Token(line[position:best_match_start], 'normal'))
            
            # 处理匹配部分
            if best_pattern:
                match_text = line[best_match_start:best_match_start + best_match_length]
                tokens.append(Token(match_text, best_token_type))
                position = best_match_start + best_match_length
            else:
                # 没有匹配，添加剩余文本
                tokens.append(Token(line[position:], 'normal'))
                break
        
        return tokens


class PlainTextSyntaxHighlighter(SyntaxHighlighter):
    """
    纯文本语法高亮器（不进行任何高亮）
    """
    def highlight(self, content: str) -> List[List[Token]]:
        lines = content.split('\n')
        return [[Token(line, 'normal')] for line in lines]


class SyntaxHighlighterFactory:
    """
    语法高亮器工厂类，用于创建不同语言的语法高亮器
    """
    def __init__(self):
        self.highlighters = {
            'sql': SqlSyntaxHighlighter,
            'plaintext': PlainTextSyntaxHighlighter
            # 可以添加更多语言的高亮器
        }
    
    def register_highlighter(self, language_id: str, highlighter_class):
        """
        注册新的语法高亮器
        
        Args:
            language_id: 语言标识符
            highlighter_class: 高亮器类
        """
        self.highlighters[language_id] = highlighter_class
    
    def get_highlighter(self, language_id: str) -> SyntaxHighlighter:
        """
        获取语法高亮器
        
        Args:
            language_id: 语言标识符
            
        Returns:
            SyntaxHighlighter: 语法高亮器实例
        """
        highlighter_class = self.highlighters.get(language_id, PlainTextSyntaxHighlighter)
        return highlighter_class()


# 创建全局语法高亮器工厂实例
syntax_highlighter_factory = SyntaxHighlighterFactory()