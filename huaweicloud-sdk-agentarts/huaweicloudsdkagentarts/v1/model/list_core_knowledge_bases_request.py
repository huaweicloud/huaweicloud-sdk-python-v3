# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListCoreKnowledgeBasesRequest:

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
        'status': 'str',
        'offset': 'int',
        'limit': 'int'
    }

    attribute_map = {
        'id': 'id',
        'name': 'name',
        'status': 'status',
        'offset': 'offset',
        'limit': 'limit'
    }

    def __init__(self, id=None, name=None, status=None, offset=None, limit=None):
        r"""ListCoreKnowledgeBasesRequest

        The model defined in huaweicloud sdk

        :param id: 知识库ID，唯一标识一个知识库，最小长度：0，最大长度：64
        :type id: str
        :param name: 名称，支持模糊查询，最小长度：0，最大长度：64
        :type name: str
        :param status: 状态。（CREATING：创建中；RUNNING：运行中；CREATE_FAILED：创建失败）
        :type status: str
        :param offset: 偏移量，最小值：0，最大值：10000，默认值：0
        :type offset: int
        :param limit: 最大返回数量，最小值：1，最大值：1000，默认值：10
        :type limit: int
        """
        
        

        self._id = None
        self._name = None
        self._status = None
        self._offset = None
        self._limit = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if name is not None:
            self.name = name
        if status is not None:
            self.status = status
        if offset is not None:
            self.offset = offset
        if limit is not None:
            self.limit = limit

    @property
    def id(self):
        r"""Gets the id of this ListCoreKnowledgeBasesRequest.

        知识库ID，唯一标识一个知识库，最小长度：0，最大长度：64

        :return: The id of this ListCoreKnowledgeBasesRequest.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this ListCoreKnowledgeBasesRequest.

        知识库ID，唯一标识一个知识库，最小长度：0，最大长度：64

        :param id: The id of this ListCoreKnowledgeBasesRequest.
        :type id: str
        """
        self._id = id

    @property
    def name(self):
        r"""Gets the name of this ListCoreKnowledgeBasesRequest.

        名称，支持模糊查询，最小长度：0，最大长度：64

        :return: The name of this ListCoreKnowledgeBasesRequest.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ListCoreKnowledgeBasesRequest.

        名称，支持模糊查询，最小长度：0，最大长度：64

        :param name: The name of this ListCoreKnowledgeBasesRequest.
        :type name: str
        """
        self._name = name

    @property
    def status(self):
        r"""Gets the status of this ListCoreKnowledgeBasesRequest.

        状态。（CREATING：创建中；RUNNING：运行中；CREATE_FAILED：创建失败）

        :return: The status of this ListCoreKnowledgeBasesRequest.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ListCoreKnowledgeBasesRequest.

        状态。（CREATING：创建中；RUNNING：运行中；CREATE_FAILED：创建失败）

        :param status: The status of this ListCoreKnowledgeBasesRequest.
        :type status: str
        """
        self._status = status

    @property
    def offset(self):
        r"""Gets the offset of this ListCoreKnowledgeBasesRequest.

        偏移量，最小值：0，最大值：10000，默认值：0

        :return: The offset of this ListCoreKnowledgeBasesRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListCoreKnowledgeBasesRequest.

        偏移量，最小值：0，最大值：10000，默认值：0

        :param offset: The offset of this ListCoreKnowledgeBasesRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def limit(self):
        r"""Gets the limit of this ListCoreKnowledgeBasesRequest.

        最大返回数量，最小值：1，最大值：1000，默认值：10

        :return: The limit of this ListCoreKnowledgeBasesRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListCoreKnowledgeBasesRequest.

        最大返回数量，最小值：1，最大值：1000，默认值：10

        :param limit: The limit of this ListCoreKnowledgeBasesRequest.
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
        if not isinstance(other, ListCoreKnowledgeBasesRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
