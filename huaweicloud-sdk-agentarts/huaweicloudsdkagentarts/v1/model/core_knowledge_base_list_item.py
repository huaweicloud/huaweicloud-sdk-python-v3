# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreKnowledgeBaseListItem:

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
        'name': 'str',
        'description': 'str',
        'status': 'str',
        'failure_reason': 'str',
        'created_at': 'str',
        'updated_at': 'str'
    }

    attribute_map = {
        'id': 'id',
        'name': 'name',
        'description': 'description',
        'status': 'status',
        'failure_reason': 'failure_reason',
        'created_at': 'created_at',
        'updated_at': 'updated_at'
    }

    def __init__(self, id=None, name=None, description=None, status=None, failure_reason=None, created_at=None, updated_at=None):
        r"""CoreKnowledgeBaseListItem

        The model defined in huaweicloud sdk

        :param id: 知识库ID，最小长度：0，最大长度：64
        :type id: str
        :param name: 知识库名称，最小长度：1，最大长度：64，正则：^[a-zA-Z0-9-]+$
        :type name: str
        :param description: 知识库的描述，尽可能的准确简短描述知识库的用途，最小长度：0，最大长度：1000
        :type description: str
        :param status: 知识库状态。（CREATING：创建中；RUNNING：运行中；CREATE_FAILED：创建失败）
        :type status: str
        :param failure_reason: 知识库创建失败的原因，已按请求语言（Accept-Language）本地化。
        :type failure_reason: str
        :param created_at: 知识库创建时间，ISO 8601格式。
        :type created_at: str
        :param updated_at: 知识库最后更新时间，ISO 8601格式。
        :type updated_at: str
        """
        
        

        self._id = None
        self._name = None
        self._description = None
        self._status = None
        self._failure_reason = None
        self._created_at = None
        self._updated_at = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if name is not None:
            self.name = name
        if description is not None:
            self.description = description
        if status is not None:
            self.status = status
        if failure_reason is not None:
            self.failure_reason = failure_reason
        if created_at is not None:
            self.created_at = created_at
        if updated_at is not None:
            self.updated_at = updated_at

    @property
    def id(self):
        r"""Gets the id of this CoreKnowledgeBaseListItem.

        知识库ID，最小长度：0，最大长度：64

        :return: The id of this CoreKnowledgeBaseListItem.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this CoreKnowledgeBaseListItem.

        知识库ID，最小长度：0，最大长度：64

        :param id: The id of this CoreKnowledgeBaseListItem.
        :type id: str
        """
        self._id = id

    @property
    def name(self):
        r"""Gets the name of this CoreKnowledgeBaseListItem.

        知识库名称，最小长度：1，最大长度：64，正则：^[a-zA-Z0-9-]+$

        :return: The name of this CoreKnowledgeBaseListItem.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CoreKnowledgeBaseListItem.

        知识库名称，最小长度：1，最大长度：64，正则：^[a-zA-Z0-9-]+$

        :param name: The name of this CoreKnowledgeBaseListItem.
        :type name: str
        """
        self._name = name

    @property
    def description(self):
        r"""Gets the description of this CoreKnowledgeBaseListItem.

        知识库的描述，尽可能的准确简短描述知识库的用途，最小长度：0，最大长度：1000

        :return: The description of this CoreKnowledgeBaseListItem.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this CoreKnowledgeBaseListItem.

        知识库的描述，尽可能的准确简短描述知识库的用途，最小长度：0，最大长度：1000

        :param description: The description of this CoreKnowledgeBaseListItem.
        :type description: str
        """
        self._description = description

    @property
    def status(self):
        r"""Gets the status of this CoreKnowledgeBaseListItem.

        知识库状态。（CREATING：创建中；RUNNING：运行中；CREATE_FAILED：创建失败）

        :return: The status of this CoreKnowledgeBaseListItem.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this CoreKnowledgeBaseListItem.

        知识库状态。（CREATING：创建中；RUNNING：运行中；CREATE_FAILED：创建失败）

        :param status: The status of this CoreKnowledgeBaseListItem.
        :type status: str
        """
        self._status = status

    @property
    def failure_reason(self):
        r"""Gets the failure_reason of this CoreKnowledgeBaseListItem.

        知识库创建失败的原因，已按请求语言（Accept-Language）本地化。

        :return: The failure_reason of this CoreKnowledgeBaseListItem.
        :rtype: str
        """
        return self._failure_reason

    @failure_reason.setter
    def failure_reason(self, failure_reason):
        r"""Sets the failure_reason of this CoreKnowledgeBaseListItem.

        知识库创建失败的原因，已按请求语言（Accept-Language）本地化。

        :param failure_reason: The failure_reason of this CoreKnowledgeBaseListItem.
        :type failure_reason: str
        """
        self._failure_reason = failure_reason

    @property
    def created_at(self):
        r"""Gets the created_at of this CoreKnowledgeBaseListItem.

        知识库创建时间，ISO 8601格式。

        :return: The created_at of this CoreKnowledgeBaseListItem.
        :rtype: str
        """
        return self._created_at

    @created_at.setter
    def created_at(self, created_at):
        r"""Sets the created_at of this CoreKnowledgeBaseListItem.

        知识库创建时间，ISO 8601格式。

        :param created_at: The created_at of this CoreKnowledgeBaseListItem.
        :type created_at: str
        """
        self._created_at = created_at

    @property
    def updated_at(self):
        r"""Gets the updated_at of this CoreKnowledgeBaseListItem.

        知识库最后更新时间，ISO 8601格式。

        :return: The updated_at of this CoreKnowledgeBaseListItem.
        :rtype: str
        """
        return self._updated_at

    @updated_at.setter
    def updated_at(self, updated_at):
        r"""Sets the updated_at of this CoreKnowledgeBaseListItem.

        知识库最后更新时间，ISO 8601格式。

        :param updated_at: The updated_at of this CoreKnowledgeBaseListItem.
        :type updated_at: str
        """
        self._updated_at = updated_at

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
        if not isinstance(other, CoreKnowledgeBaseListItem):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
