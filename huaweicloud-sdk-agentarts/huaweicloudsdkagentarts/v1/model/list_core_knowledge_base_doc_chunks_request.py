# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListCoreKnowledgeBaseDocChunksRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'knowledge_base_id': 'str',
        'doc_id': 'str',
        'chunk_text': 'str',
        'chunk_title': 'str',
        'chunk_id': 'str',
        'offset': 'int',
        'limit': 'int'
    }

    attribute_map = {
        'knowledge_base_id': 'knowledge_base_id',
        'doc_id': 'doc_id',
        'chunk_text': 'chunk_text',
        'chunk_title': 'chunk_title',
        'chunk_id': 'chunk_id',
        'offset': 'offset',
        'limit': 'limit'
    }

    def __init__(self, knowledge_base_id=None, doc_id=None, chunk_text=None, chunk_title=None, chunk_id=None, offset=None, limit=None):
        r"""ListCoreKnowledgeBaseDocChunksRequest

        The model defined in huaweicloud sdk

        :param knowledge_base_id: 知识库ID，唯一标识一个知识库，最小长度：1，最大长度：64
        :type knowledge_base_id: str
        :param doc_id: 文档ID，唯一标识一个文档，最小长度：1，最大长度：64
        :type doc_id: str
        :param chunk_text: 切片正文关键字，按连续文字匹配过滤切片列表，最小长度：1，最大长度：2048
        :type chunk_text: str
        :param chunk_title: 切片标题关键字，按连续文字匹配过滤切片列表，最小长度：1，最大长度：2048
        :type chunk_title: str
        :param chunk_id: 切片ID，精确匹配过滤切片列表，最小长度：1，最大长度：64
        :type chunk_id: str
        :param offset: 偏移量，最小值：0，最大值：10000，默认值：0
        :type offset: int
        :param limit: 最大返回数量，最小值：1，最大值：1000，默认值：10
        :type limit: int
        """
        
        

        self._knowledge_base_id = None
        self._doc_id = None
        self._chunk_text = None
        self._chunk_title = None
        self._chunk_id = None
        self._offset = None
        self._limit = None
        self.discriminator = None

        self.knowledge_base_id = knowledge_base_id
        if doc_id is not None:
            self.doc_id = doc_id
        if chunk_text is not None:
            self.chunk_text = chunk_text
        if chunk_title is not None:
            self.chunk_title = chunk_title
        if chunk_id is not None:
            self.chunk_id = chunk_id
        if offset is not None:
            self.offset = offset
        if limit is not None:
            self.limit = limit

    @property
    def knowledge_base_id(self):
        r"""Gets the knowledge_base_id of this ListCoreKnowledgeBaseDocChunksRequest.

        知识库ID，唯一标识一个知识库，最小长度：1，最大长度：64

        :return: The knowledge_base_id of this ListCoreKnowledgeBaseDocChunksRequest.
        :rtype: str
        """
        return self._knowledge_base_id

    @knowledge_base_id.setter
    def knowledge_base_id(self, knowledge_base_id):
        r"""Sets the knowledge_base_id of this ListCoreKnowledgeBaseDocChunksRequest.

        知识库ID，唯一标识一个知识库，最小长度：1，最大长度：64

        :param knowledge_base_id: The knowledge_base_id of this ListCoreKnowledgeBaseDocChunksRequest.
        :type knowledge_base_id: str
        """
        self._knowledge_base_id = knowledge_base_id

    @property
    def doc_id(self):
        r"""Gets the doc_id of this ListCoreKnowledgeBaseDocChunksRequest.

        文档ID，唯一标识一个文档，最小长度：1，最大长度：64

        :return: The doc_id of this ListCoreKnowledgeBaseDocChunksRequest.
        :rtype: str
        """
        return self._doc_id

    @doc_id.setter
    def doc_id(self, doc_id):
        r"""Sets the doc_id of this ListCoreKnowledgeBaseDocChunksRequest.

        文档ID，唯一标识一个文档，最小长度：1，最大长度：64

        :param doc_id: The doc_id of this ListCoreKnowledgeBaseDocChunksRequest.
        :type doc_id: str
        """
        self._doc_id = doc_id

    @property
    def chunk_text(self):
        r"""Gets the chunk_text of this ListCoreKnowledgeBaseDocChunksRequest.

        切片正文关键字，按连续文字匹配过滤切片列表，最小长度：1，最大长度：2048

        :return: The chunk_text of this ListCoreKnowledgeBaseDocChunksRequest.
        :rtype: str
        """
        return self._chunk_text

    @chunk_text.setter
    def chunk_text(self, chunk_text):
        r"""Sets the chunk_text of this ListCoreKnowledgeBaseDocChunksRequest.

        切片正文关键字，按连续文字匹配过滤切片列表，最小长度：1，最大长度：2048

        :param chunk_text: The chunk_text of this ListCoreKnowledgeBaseDocChunksRequest.
        :type chunk_text: str
        """
        self._chunk_text = chunk_text

    @property
    def chunk_title(self):
        r"""Gets the chunk_title of this ListCoreKnowledgeBaseDocChunksRequest.

        切片标题关键字，按连续文字匹配过滤切片列表，最小长度：1，最大长度：2048

        :return: The chunk_title of this ListCoreKnowledgeBaseDocChunksRequest.
        :rtype: str
        """
        return self._chunk_title

    @chunk_title.setter
    def chunk_title(self, chunk_title):
        r"""Sets the chunk_title of this ListCoreKnowledgeBaseDocChunksRequest.

        切片标题关键字，按连续文字匹配过滤切片列表，最小长度：1，最大长度：2048

        :param chunk_title: The chunk_title of this ListCoreKnowledgeBaseDocChunksRequest.
        :type chunk_title: str
        """
        self._chunk_title = chunk_title

    @property
    def chunk_id(self):
        r"""Gets the chunk_id of this ListCoreKnowledgeBaseDocChunksRequest.

        切片ID，精确匹配过滤切片列表，最小长度：1，最大长度：64

        :return: The chunk_id of this ListCoreKnowledgeBaseDocChunksRequest.
        :rtype: str
        """
        return self._chunk_id

    @chunk_id.setter
    def chunk_id(self, chunk_id):
        r"""Sets the chunk_id of this ListCoreKnowledgeBaseDocChunksRequest.

        切片ID，精确匹配过滤切片列表，最小长度：1，最大长度：64

        :param chunk_id: The chunk_id of this ListCoreKnowledgeBaseDocChunksRequest.
        :type chunk_id: str
        """
        self._chunk_id = chunk_id

    @property
    def offset(self):
        r"""Gets the offset of this ListCoreKnowledgeBaseDocChunksRequest.

        偏移量，最小值：0，最大值：10000，默认值：0

        :return: The offset of this ListCoreKnowledgeBaseDocChunksRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListCoreKnowledgeBaseDocChunksRequest.

        偏移量，最小值：0，最大值：10000，默认值：0

        :param offset: The offset of this ListCoreKnowledgeBaseDocChunksRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def limit(self):
        r"""Gets the limit of this ListCoreKnowledgeBaseDocChunksRequest.

        最大返回数量，最小值：1，最大值：1000，默认值：10

        :return: The limit of this ListCoreKnowledgeBaseDocChunksRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListCoreKnowledgeBaseDocChunksRequest.

        最大返回数量，最小值：1，最大值：1000，默认值：10

        :param limit: The limit of this ListCoreKnowledgeBaseDocChunksRequest.
        :type limit: int
        """
        self._limit = limit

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
        if not isinstance(other, ListCoreKnowledgeBaseDocChunksRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
