# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateCoreKnowledgeBaseDocChunkRequest:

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
        'chunk_id': 'str',
        'body': 'UpdateCoreKnowledgeBaseDocChunkRequestBody'
    }

    attribute_map = {
        'knowledge_base_id': 'knowledge_base_id',
        'doc_id': 'doc_id',
        'chunk_id': 'chunk_id',
        'body': 'body'
    }

    def __init__(self, knowledge_base_id=None, doc_id=None, chunk_id=None, body=None):
        r"""UpdateCoreKnowledgeBaseDocChunkRequest

        The model defined in huaweicloud sdk

        :param knowledge_base_id: 知识库ID，唯一标识一个知识库，最小长度：1，最大长度：64
        :type knowledge_base_id: str
        :param doc_id: 文档ID，唯一标识一个文档，最小长度：1，最大长度：64
        :type doc_id: str
        :param chunk_id: 切片ID，唯一标识一个文档切片，最小长度：1，最大长度：64
        :type chunk_id: str
        :param body: 
        :type body: :class:`huaweicloudsdkagentarts.v1.UpdateCoreKnowledgeBaseDocChunkRequestBody`
        """
        
        

        self._knowledge_base_id = None
        self._doc_id = None
        self._chunk_id = None
        self._body = None
        self.discriminator = None

        self.knowledge_base_id = knowledge_base_id
        self.doc_id = doc_id
        self.chunk_id = chunk_id
        if body is not None:
            self.body = body

    @property
    def knowledge_base_id(self):
        r"""Gets the knowledge_base_id of this UpdateCoreKnowledgeBaseDocChunkRequest.

        知识库ID，唯一标识一个知识库，最小长度：1，最大长度：64

        :return: The knowledge_base_id of this UpdateCoreKnowledgeBaseDocChunkRequest.
        :rtype: str
        """
        return self._knowledge_base_id

    @knowledge_base_id.setter
    def knowledge_base_id(self, knowledge_base_id):
        r"""Sets the knowledge_base_id of this UpdateCoreKnowledgeBaseDocChunkRequest.

        知识库ID，唯一标识一个知识库，最小长度：1，最大长度：64

        :param knowledge_base_id: The knowledge_base_id of this UpdateCoreKnowledgeBaseDocChunkRequest.
        :type knowledge_base_id: str
        """
        self._knowledge_base_id = knowledge_base_id

    @property
    def doc_id(self):
        r"""Gets the doc_id of this UpdateCoreKnowledgeBaseDocChunkRequest.

        文档ID，唯一标识一个文档，最小长度：1，最大长度：64

        :return: The doc_id of this UpdateCoreKnowledgeBaseDocChunkRequest.
        :rtype: str
        """
        return self._doc_id

    @doc_id.setter
    def doc_id(self, doc_id):
        r"""Sets the doc_id of this UpdateCoreKnowledgeBaseDocChunkRequest.

        文档ID，唯一标识一个文档，最小长度：1，最大长度：64

        :param doc_id: The doc_id of this UpdateCoreKnowledgeBaseDocChunkRequest.
        :type doc_id: str
        """
        self._doc_id = doc_id

    @property
    def chunk_id(self):
        r"""Gets the chunk_id of this UpdateCoreKnowledgeBaseDocChunkRequest.

        切片ID，唯一标识一个文档切片，最小长度：1，最大长度：64

        :return: The chunk_id of this UpdateCoreKnowledgeBaseDocChunkRequest.
        :rtype: str
        """
        return self._chunk_id

    @chunk_id.setter
    def chunk_id(self, chunk_id):
        r"""Sets the chunk_id of this UpdateCoreKnowledgeBaseDocChunkRequest.

        切片ID，唯一标识一个文档切片，最小长度：1，最大长度：64

        :param chunk_id: The chunk_id of this UpdateCoreKnowledgeBaseDocChunkRequest.
        :type chunk_id: str
        """
        self._chunk_id = chunk_id

    @property
    def body(self):
        r"""Gets the body of this UpdateCoreKnowledgeBaseDocChunkRequest.

        :return: The body of this UpdateCoreKnowledgeBaseDocChunkRequest.
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateCoreKnowledgeBaseDocChunkRequestBody`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this UpdateCoreKnowledgeBaseDocChunkRequest.

        :param body: The body of this UpdateCoreKnowledgeBaseDocChunkRequest.
        :type body: :class:`huaweicloudsdkagentarts.v1.UpdateCoreKnowledgeBaseDocChunkRequestBody`
        """
        self._body = body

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
        if not isinstance(other, UpdateCoreKnowledgeBaseDocChunkRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
