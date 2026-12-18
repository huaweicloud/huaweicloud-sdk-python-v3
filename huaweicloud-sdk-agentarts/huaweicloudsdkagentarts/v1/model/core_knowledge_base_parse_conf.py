# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreKnowledgeBaseParseConf:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'chunking_algorithm': 'str',
        'char_limit': 'int',
        'delimiters': 'list[str]'
    }

    attribute_map = {
        'chunking_algorithm': 'chunking_algorithm',
        'char_limit': 'char_limit',
        'delimiters': 'delimiters'
    }

    def __init__(self, chunking_algorithm=None, char_limit=None, delimiters=None):
        r"""CoreKnowledgeBaseParseConf

        The model defined in huaweicloud sdk

        :param chunking_algorithm: chunk的分割算法，默认auto。（auto：智能切分；max_char_length：固定字符长度切分；delimiters：字符切分）
        :type chunking_algorithm: str
        :param char_limit: max_char_length算法配置，配置其他算法时此配置无效，最小值：100，最大值：8000，默认值：2048
        :type char_limit: int
        :param delimiters: delimiters算法配置，配置其他算法时此配置无效。delimiters算法时必填，当前为string单个切分算法，数组元素为字符串，表示切分时使用的分隔符，数组长度：1 - 100
        :type delimiters: list[str]
        """
        
        

        self._chunking_algorithm = None
        self._char_limit = None
        self._delimiters = None
        self.discriminator = None

        if chunking_algorithm is not None:
            self.chunking_algorithm = chunking_algorithm
        if char_limit is not None:
            self.char_limit = char_limit
        if delimiters is not None:
            self.delimiters = delimiters

    @property
    def chunking_algorithm(self):
        r"""Gets the chunking_algorithm of this CoreKnowledgeBaseParseConf.

        chunk的分割算法，默认auto。（auto：智能切分；max_char_length：固定字符长度切分；delimiters：字符切分）

        :return: The chunking_algorithm of this CoreKnowledgeBaseParseConf.
        :rtype: str
        """
        return self._chunking_algorithm

    @chunking_algorithm.setter
    def chunking_algorithm(self, chunking_algorithm):
        r"""Sets the chunking_algorithm of this CoreKnowledgeBaseParseConf.

        chunk的分割算法，默认auto。（auto：智能切分；max_char_length：固定字符长度切分；delimiters：字符切分）

        :param chunking_algorithm: The chunking_algorithm of this CoreKnowledgeBaseParseConf.
        :type chunking_algorithm: str
        """
        self._chunking_algorithm = chunking_algorithm

    @property
    def char_limit(self):
        r"""Gets the char_limit of this CoreKnowledgeBaseParseConf.

        max_char_length算法配置，配置其他算法时此配置无效，最小值：100，最大值：8000，默认值：2048

        :return: The char_limit of this CoreKnowledgeBaseParseConf.
        :rtype: int
        """
        return self._char_limit

    @char_limit.setter
    def char_limit(self, char_limit):
        r"""Sets the char_limit of this CoreKnowledgeBaseParseConf.

        max_char_length算法配置，配置其他算法时此配置无效，最小值：100，最大值：8000，默认值：2048

        :param char_limit: The char_limit of this CoreKnowledgeBaseParseConf.
        :type char_limit: int
        """
        self._char_limit = char_limit

    @property
    def delimiters(self):
        r"""Gets the delimiters of this CoreKnowledgeBaseParseConf.

        delimiters算法配置，配置其他算法时此配置无效。delimiters算法时必填，当前为string单个切分算法，数组元素为字符串，表示切分时使用的分隔符，数组长度：1 - 100

        :return: The delimiters of this CoreKnowledgeBaseParseConf.
        :rtype: list[str]
        """
        return self._delimiters

    @delimiters.setter
    def delimiters(self, delimiters):
        r"""Sets the delimiters of this CoreKnowledgeBaseParseConf.

        delimiters算法配置，配置其他算法时此配置无效。delimiters算法时必填，当前为string单个切分算法，数组元素为字符串，表示切分时使用的分隔符，数组长度：1 - 100

        :param delimiters: The delimiters of this CoreKnowledgeBaseParseConf.
        :type delimiters: list[str]
        """
        self._delimiters = delimiters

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
        if not isinstance(other, CoreKnowledgeBaseParseConf):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
