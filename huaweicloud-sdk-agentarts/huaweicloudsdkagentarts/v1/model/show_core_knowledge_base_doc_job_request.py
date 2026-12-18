# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowCoreKnowledgeBaseDocJobRequest:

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
        'job_id': 'str'
    }

    attribute_map = {
        'knowledge_base_id': 'knowledge_base_id',
        'job_id': 'job_id'
    }

    def __init__(self, knowledge_base_id=None, job_id=None):
        r"""ShowCoreKnowledgeBaseDocJobRequest

        The model defined in huaweicloud sdk

        :param knowledge_base_id: 知识库ID，唯一标识一个知识库，最小长度：1，最大长度：64
        :type knowledge_base_id: str
        :param job_id: 任务ID，由上传知识库文档接口返回，最小长度：1，最大长度：64
        :type job_id: str
        """
        
        

        self._knowledge_base_id = None
        self._job_id = None
        self.discriminator = None

        self.knowledge_base_id = knowledge_base_id
        self.job_id = job_id

    @property
    def knowledge_base_id(self):
        r"""Gets the knowledge_base_id of this ShowCoreKnowledgeBaseDocJobRequest.

        知识库ID，唯一标识一个知识库，最小长度：1，最大长度：64

        :return: The knowledge_base_id of this ShowCoreKnowledgeBaseDocJobRequest.
        :rtype: str
        """
        return self._knowledge_base_id

    @knowledge_base_id.setter
    def knowledge_base_id(self, knowledge_base_id):
        r"""Sets the knowledge_base_id of this ShowCoreKnowledgeBaseDocJobRequest.

        知识库ID，唯一标识一个知识库，最小长度：1，最大长度：64

        :param knowledge_base_id: The knowledge_base_id of this ShowCoreKnowledgeBaseDocJobRequest.
        :type knowledge_base_id: str
        """
        self._knowledge_base_id = knowledge_base_id

    @property
    def job_id(self):
        r"""Gets the job_id of this ShowCoreKnowledgeBaseDocJobRequest.

        任务ID，由上传知识库文档接口返回，最小长度：1，最大长度：64

        :return: The job_id of this ShowCoreKnowledgeBaseDocJobRequest.
        :rtype: str
        """
        return self._job_id

    @job_id.setter
    def job_id(self, job_id):
        r"""Sets the job_id of this ShowCoreKnowledgeBaseDocJobRequest.

        任务ID，由上传知识库文档接口返回，最小长度：1，最大长度：64

        :param job_id: The job_id of this ShowCoreKnowledgeBaseDocJobRequest.
        :type job_id: str
        """
        self._job_id = job_id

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
        if not isinstance(other, ShowCoreKnowledgeBaseDocJobRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
