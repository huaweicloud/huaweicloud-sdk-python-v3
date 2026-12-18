# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreKnowledgeBaseDocJobItem:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'id': 'str',
        'doc_name': 'str',
        'status': 'str',
        'message': 'str'
    }

    attribute_map = {
        'id': 'id',
        'doc_name': 'doc_name',
        'status': 'status',
        'message': 'message'
    }

    def __init__(self, id=None, doc_name=None, status=None, message=None):
        r"""CoreKnowledgeBaseDocJobItem

        The model defined in huaweicloud sdk

        :param id: 导入条目 ID，同一任务内唯一，最小长度：1，最大长度：64
        :type id: str
        :param doc_name: 该篇文档的对象路径，形如 桶名/对象键，最小长度：1，最大长度：1024
        :type doc_name: str
        :param status: 该篇文档的导入状态。（INIT：排队中；RUNNING：处理中；SUCCESS：导入成功；FAIL：导入失败）
        :type status: str
        :param message: 该篇文档的失败原因，无失败为空字符串，最小长度：0，最大长度：2048
        :type message: str
        """
        
        

        self._id = None
        self._doc_name = None
        self._status = None
        self._message = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if doc_name is not None:
            self.doc_name = doc_name
        if status is not None:
            self.status = status
        if message is not None:
            self.message = message

    @property
    def id(self):
        r"""Gets the id of this CoreKnowledgeBaseDocJobItem.

        导入条目 ID，同一任务内唯一，最小长度：1，最大长度：64

        :return: The id of this CoreKnowledgeBaseDocJobItem.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this CoreKnowledgeBaseDocJobItem.

        导入条目 ID，同一任务内唯一，最小长度：1，最大长度：64

        :param id: The id of this CoreKnowledgeBaseDocJobItem.
        :type id: str
        """
        self._id = id

    @property
    def doc_name(self):
        r"""Gets the doc_name of this CoreKnowledgeBaseDocJobItem.

        该篇文档的对象路径，形如 桶名/对象键，最小长度：1，最大长度：1024

        :return: The doc_name of this CoreKnowledgeBaseDocJobItem.
        :rtype: str
        """
        return self._doc_name

    @doc_name.setter
    def doc_name(self, doc_name):
        r"""Sets the doc_name of this CoreKnowledgeBaseDocJobItem.

        该篇文档的对象路径，形如 桶名/对象键，最小长度：1，最大长度：1024

        :param doc_name: The doc_name of this CoreKnowledgeBaseDocJobItem.
        :type doc_name: str
        """
        self._doc_name = doc_name

    @property
    def status(self):
        r"""Gets the status of this CoreKnowledgeBaseDocJobItem.

        该篇文档的导入状态。（INIT：排队中；RUNNING：处理中；SUCCESS：导入成功；FAIL：导入失败）

        :return: The status of this CoreKnowledgeBaseDocJobItem.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this CoreKnowledgeBaseDocJobItem.

        该篇文档的导入状态。（INIT：排队中；RUNNING：处理中；SUCCESS：导入成功；FAIL：导入失败）

        :param status: The status of this CoreKnowledgeBaseDocJobItem.
        :type status: str
        """
        self._status = status

    @property
    def message(self):
        r"""Gets the message of this CoreKnowledgeBaseDocJobItem.

        该篇文档的失败原因，无失败为空字符串，最小长度：0，最大长度：2048

        :return: The message of this CoreKnowledgeBaseDocJobItem.
        :rtype: str
        """
        return self._message

    @message.setter
    def message(self, message):
        r"""Sets the message of this CoreKnowledgeBaseDocJobItem.

        该篇文档的失败原因，无失败为空字符串，最小长度：0，最大长度：2048

        :param message: The message of this CoreKnowledgeBaseDocJobItem.
        :type message: str
        """
        self._message = message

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
        if not isinstance(other, CoreKnowledgeBaseDocJobItem):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
