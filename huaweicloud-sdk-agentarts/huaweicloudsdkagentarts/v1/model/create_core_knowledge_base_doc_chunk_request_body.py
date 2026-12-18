# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateCoreKnowledgeBaseDocChunkRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'title': 'str',
        'chunk_text': 'str'
    }

    attribute_map = {
        'title': 'title',
        'chunk_text': 'chunk_text'
    }

    def __init__(self, title=None, chunk_text=None):
        r"""CreateCoreKnowledgeBaseDocChunkRequestBody

        The model defined in huaweicloud sdk

        :param title: 分片标题，最小长度：0，最大长度：10000
        :type title: str
        :param chunk_text: 分片内容，最小长度：1，最大长度：10000
        :type chunk_text: str
        """
        
        

        self._title = None
        self._chunk_text = None
        self.discriminator = None

        self.title = title
        self.chunk_text = chunk_text

    @property
    def title(self):
        r"""Gets the title of this CreateCoreKnowledgeBaseDocChunkRequestBody.

        分片标题，最小长度：0，最大长度：10000

        :return: The title of this CreateCoreKnowledgeBaseDocChunkRequestBody.
        :rtype: str
        """
        return self._title

    @title.setter
    def title(self, title):
        r"""Sets the title of this CreateCoreKnowledgeBaseDocChunkRequestBody.

        分片标题，最小长度：0，最大长度：10000

        :param title: The title of this CreateCoreKnowledgeBaseDocChunkRequestBody.
        :type title: str
        """
        self._title = title

    @property
    def chunk_text(self):
        r"""Gets the chunk_text of this CreateCoreKnowledgeBaseDocChunkRequestBody.

        分片内容，最小长度：1，最大长度：10000

        :return: The chunk_text of this CreateCoreKnowledgeBaseDocChunkRequestBody.
        :rtype: str
        """
        return self._chunk_text

    @chunk_text.setter
    def chunk_text(self, chunk_text):
        r"""Sets the chunk_text of this CreateCoreKnowledgeBaseDocChunkRequestBody.

        分片内容，最小长度：1，最大长度：10000

        :param chunk_text: The chunk_text of this CreateCoreKnowledgeBaseDocChunkRequestBody.
        :type chunk_text: str
        """
        self._chunk_text = chunk_text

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
        if not isinstance(other, CreateCoreKnowledgeBaseDocChunkRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
