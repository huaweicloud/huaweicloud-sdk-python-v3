# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateCoreKnowledgeBaseDocRequest:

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
        'body': 'CreateCoreKnowledgeBaseDocRequestBody'
    }

    attribute_map = {
        'knowledge_base_id': 'knowledge_base_id',
        'body': 'body'
    }

    def __init__(self, knowledge_base_id=None, body=None):
        r"""CreateCoreKnowledgeBaseDocRequest

        The model defined in huaweicloud sdk

        :param knowledge_base_id: 知识库ID，唯一标识一个知识库，最小长度：1，最大长度：64
        :type knowledge_base_id: str
        :param body: 
        :type body: :class:`huaweicloudsdkagentarts.v1.CreateCoreKnowledgeBaseDocRequestBody`
        """
        
        

        self._knowledge_base_id = None
        self._body = None
        self.discriminator = None

        self.knowledge_base_id = knowledge_base_id
        if body is not None:
            self.body = body

    @property
    def knowledge_base_id(self):
        r"""Gets the knowledge_base_id of this CreateCoreKnowledgeBaseDocRequest.

        知识库ID，唯一标识一个知识库，最小长度：1，最大长度：64

        :return: The knowledge_base_id of this CreateCoreKnowledgeBaseDocRequest.
        :rtype: str
        """
        return self._knowledge_base_id

    @knowledge_base_id.setter
    def knowledge_base_id(self, knowledge_base_id):
        r"""Sets the knowledge_base_id of this CreateCoreKnowledgeBaseDocRequest.

        知识库ID，唯一标识一个知识库，最小长度：1，最大长度：64

        :param knowledge_base_id: The knowledge_base_id of this CreateCoreKnowledgeBaseDocRequest.
        :type knowledge_base_id: str
        """
        self._knowledge_base_id = knowledge_base_id

    @property
    def body(self):
        r"""Gets the body of this CreateCoreKnowledgeBaseDocRequest.

        :return: The body of this CreateCoreKnowledgeBaseDocRequest.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CreateCoreKnowledgeBaseDocRequestBody`
        """
        return self._body

    @body.setter
    def body(self, body):
        r"""Sets the body of this CreateCoreKnowledgeBaseDocRequest.

        :param body: The body of this CreateCoreKnowledgeBaseDocRequest.
        :type body: :class:`huaweicloudsdkagentarts.v1.CreateCoreKnowledgeBaseDocRequestBody`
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
        if not isinstance(other, CreateCoreKnowledgeBaseDocRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
