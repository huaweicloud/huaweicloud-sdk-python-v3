# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreKnowledgeBaseRagChunkParserConf:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'chunk_method': 'str',
        'auto_keywords': 'int',
        'auto_questions': 'int',
        'chunk_token_num': 'int',
        'delimiter': 'list[str]'
    }

    attribute_map = {
        'chunk_method': 'chunk_method',
        'auto_keywords': 'auto_keywords',
        'auto_questions': 'auto_questions',
        'chunk_token_num': 'chunk_token_num',
        'delimiter': 'delimiter'
    }

    def __init__(self, chunk_method=None, auto_keywords=None, auto_questions=None, chunk_token_num=None, delimiter=None):
        r"""CoreKnowledgeBaseRagChunkParserConf

        The model defined in huaweicloud sdk

        :param chunk_method: 切片类型，默认naive。（naive：通用；qa：问答；table：表格；book：书籍；laws：法律条文；one：直接作为一个切片）
        :type chunk_method: str
        :param auto_keywords: 自动关键词提取，最小值：0，最大值：32，默认值：0
        :type auto_keywords: int
        :param auto_questions: 自动问题提取，最小值：0，最大值：10，默认值：0
        :type auto_questions: int
        :param chunk_token_num: 建议文本块大小，最小值：1，最大值：2048，默认值：512
        :type chunk_token_num: int
        :param delimiter: 分段标识符ID列表：支持中文句号、英文句号、中文感叹号、英文感叹号、中文问号、英文问号、中文逗号、英文逗号、空格、换行，数组长度：1 - 100
        :type delimiter: list[str]
        """
        
        

        self._chunk_method = None
        self._auto_keywords = None
        self._auto_questions = None
        self._chunk_token_num = None
        self._delimiter = None
        self.discriminator = None

        if chunk_method is not None:
            self.chunk_method = chunk_method
        if auto_keywords is not None:
            self.auto_keywords = auto_keywords
        if auto_questions is not None:
            self.auto_questions = auto_questions
        if chunk_token_num is not None:
            self.chunk_token_num = chunk_token_num
        if delimiter is not None:
            self.delimiter = delimiter

    @property
    def chunk_method(self):
        r"""Gets the chunk_method of this CoreKnowledgeBaseRagChunkParserConf.

        切片类型，默认naive。（naive：通用；qa：问答；table：表格；book：书籍；laws：法律条文；one：直接作为一个切片）

        :return: The chunk_method of this CoreKnowledgeBaseRagChunkParserConf.
        :rtype: str
        """
        return self._chunk_method

    @chunk_method.setter
    def chunk_method(self, chunk_method):
        r"""Sets the chunk_method of this CoreKnowledgeBaseRagChunkParserConf.

        切片类型，默认naive。（naive：通用；qa：问答；table：表格；book：书籍；laws：法律条文；one：直接作为一个切片）

        :param chunk_method: The chunk_method of this CoreKnowledgeBaseRagChunkParserConf.
        :type chunk_method: str
        """
        self._chunk_method = chunk_method

    @property
    def auto_keywords(self):
        r"""Gets the auto_keywords of this CoreKnowledgeBaseRagChunkParserConf.

        自动关键词提取，最小值：0，最大值：32，默认值：0

        :return: The auto_keywords of this CoreKnowledgeBaseRagChunkParserConf.
        :rtype: int
        """
        return self._auto_keywords

    @auto_keywords.setter
    def auto_keywords(self, auto_keywords):
        r"""Sets the auto_keywords of this CoreKnowledgeBaseRagChunkParserConf.

        自动关键词提取，最小值：0，最大值：32，默认值：0

        :param auto_keywords: The auto_keywords of this CoreKnowledgeBaseRagChunkParserConf.
        :type auto_keywords: int
        """
        self._auto_keywords = auto_keywords

    @property
    def auto_questions(self):
        r"""Gets the auto_questions of this CoreKnowledgeBaseRagChunkParserConf.

        自动问题提取，最小值：0，最大值：10，默认值：0

        :return: The auto_questions of this CoreKnowledgeBaseRagChunkParserConf.
        :rtype: int
        """
        return self._auto_questions

    @auto_questions.setter
    def auto_questions(self, auto_questions):
        r"""Sets the auto_questions of this CoreKnowledgeBaseRagChunkParserConf.

        自动问题提取，最小值：0，最大值：10，默认值：0

        :param auto_questions: The auto_questions of this CoreKnowledgeBaseRagChunkParserConf.
        :type auto_questions: int
        """
        self._auto_questions = auto_questions

    @property
    def chunk_token_num(self):
        r"""Gets the chunk_token_num of this CoreKnowledgeBaseRagChunkParserConf.

        建议文本块大小，最小值：1，最大值：2048，默认值：512

        :return: The chunk_token_num of this CoreKnowledgeBaseRagChunkParserConf.
        :rtype: int
        """
        return self._chunk_token_num

    @chunk_token_num.setter
    def chunk_token_num(self, chunk_token_num):
        r"""Sets the chunk_token_num of this CoreKnowledgeBaseRagChunkParserConf.

        建议文本块大小，最小值：1，最大值：2048，默认值：512

        :param chunk_token_num: The chunk_token_num of this CoreKnowledgeBaseRagChunkParserConf.
        :type chunk_token_num: int
        """
        self._chunk_token_num = chunk_token_num

    @property
    def delimiter(self):
        r"""Gets the delimiter of this CoreKnowledgeBaseRagChunkParserConf.

        分段标识符ID列表：支持中文句号、英文句号、中文感叹号、英文感叹号、中文问号、英文问号、中文逗号、英文逗号、空格、换行，数组长度：1 - 100

        :return: The delimiter of this CoreKnowledgeBaseRagChunkParserConf.
        :rtype: list[str]
        """
        return self._delimiter

    @delimiter.setter
    def delimiter(self, delimiter):
        r"""Sets the delimiter of this CoreKnowledgeBaseRagChunkParserConf.

        分段标识符ID列表：支持中文句号、英文句号、中文感叹号、英文感叹号、中文问号、英文问号、中文逗号、英文逗号、空格、换行，数组长度：1 - 100

        :param delimiter: The delimiter of this CoreKnowledgeBaseRagChunkParserConf.
        :type delimiter: list[str]
        """
        self._delimiter = delimiter

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, CoreKnowledgeBaseRagChunkParserConf):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
