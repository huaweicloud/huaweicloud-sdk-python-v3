# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListAssistAuthConfigsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'config_id': 'str',
        'name': 'str',
        'auth_type': 'str',
        'enabled': 'bool',
        'access_mode': 'str',
        'priority': 'int',
        'keyword': 'str',
        'offset': 'int',
        'limit': 'int'
    }

    attribute_map = {
        'config_id': 'config_id',
        'name': 'name',
        'auth_type': 'auth_type',
        'enabled': 'enabled',
        'access_mode': 'access_mode',
        'priority': 'priority',
        'keyword': 'keyword',
        'offset': 'offset',
        'limit': 'limit'
    }

    def __init__(self, config_id=None, name=None, auth_type=None, enabled=None, access_mode=None, priority=None, keyword=None, offset=None, limit=None):
        r"""ListAssistAuthConfigsRequest

        The model defined in huaweicloud sdk

        :param config_id: 策略ID。
        :type config_id: str
        :param name: 策略名称。
        :type name: str
        :param auth_type: 认证类型。
        :type auth_type: str
        :param enabled: 是否启用。
        :type enabled: bool
        :param access_mode: 接入模式： - INTERNET：互联网接入。 - DEDICATED：专线接入。 - BOTH: 全部。
        :type access_mode: str
        :param priority: 优先级。
        :type priority: int
        :param keyword: 模糊查询关键词。
        :type keyword: str
        :param offset: 用于分页查询，查询的起始记录序号，从0开始。
        :type offset: int
        :param limit: 用于分页查询，返回查询应用对象限制。取值范围1-100，默认值是20。
        :type limit: int
        """
        
        

        self._config_id = None
        self._name = None
        self._auth_type = None
        self._enabled = None
        self._access_mode = None
        self._priority = None
        self._keyword = None
        self._offset = None
        self._limit = None
        self.discriminator = None

        if config_id is not None:
            self.config_id = config_id
        if name is not None:
            self.name = name
        if auth_type is not None:
            self.auth_type = auth_type
        if enabled is not None:
            self.enabled = enabled
        if access_mode is not None:
            self.access_mode = access_mode
        if priority is not None:
            self.priority = priority
        if keyword is not None:
            self.keyword = keyword
        if offset is not None:
            self.offset = offset
        if limit is not None:
            self.limit = limit

    @property
    def config_id(self):
        r"""Gets the config_id of this ListAssistAuthConfigsRequest.

        策略ID。

        :return: The config_id of this ListAssistAuthConfigsRequest.
        :rtype: str
        """
        return self._config_id

    @config_id.setter
    def config_id(self, config_id):
        r"""Sets the config_id of this ListAssistAuthConfigsRequest.

        策略ID。

        :param config_id: The config_id of this ListAssistAuthConfigsRequest.
        :type config_id: str
        """
        self._config_id = config_id

    @property
    def name(self):
        r"""Gets the name of this ListAssistAuthConfigsRequest.

        策略名称。

        :return: The name of this ListAssistAuthConfigsRequest.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ListAssistAuthConfigsRequest.

        策略名称。

        :param name: The name of this ListAssistAuthConfigsRequest.
        :type name: str
        """
        self._name = name

    @property
    def auth_type(self):
        r"""Gets the auth_type of this ListAssistAuthConfigsRequest.

        认证类型。

        :return: The auth_type of this ListAssistAuthConfigsRequest.
        :rtype: str
        """
        return self._auth_type

    @auth_type.setter
    def auth_type(self, auth_type):
        r"""Sets the auth_type of this ListAssistAuthConfigsRequest.

        认证类型。

        :param auth_type: The auth_type of this ListAssistAuthConfigsRequest.
        :type auth_type: str
        """
        self._auth_type = auth_type

    @property
    def enabled(self):
        r"""Gets the enabled of this ListAssistAuthConfigsRequest.

        是否启用。

        :return: The enabled of this ListAssistAuthConfigsRequest.
        :rtype: bool
        """
        return self._enabled

    @enabled.setter
    def enabled(self, enabled):
        r"""Sets the enabled of this ListAssistAuthConfigsRequest.

        是否启用。

        :param enabled: The enabled of this ListAssistAuthConfigsRequest.
        :type enabled: bool
        """
        self._enabled = enabled

    @property
    def access_mode(self):
        r"""Gets the access_mode of this ListAssistAuthConfigsRequest.

        接入模式： - INTERNET：互联网接入。 - DEDICATED：专线接入。 - BOTH: 全部。

        :return: The access_mode of this ListAssistAuthConfigsRequest.
        :rtype: str
        """
        return self._access_mode

    @access_mode.setter
    def access_mode(self, access_mode):
        r"""Sets the access_mode of this ListAssistAuthConfigsRequest.

        接入模式： - INTERNET：互联网接入。 - DEDICATED：专线接入。 - BOTH: 全部。

        :param access_mode: The access_mode of this ListAssistAuthConfigsRequest.
        :type access_mode: str
        """
        self._access_mode = access_mode

    @property
    def priority(self):
        r"""Gets the priority of this ListAssistAuthConfigsRequest.

        优先级。

        :return: The priority of this ListAssistAuthConfigsRequest.
        :rtype: int
        """
        return self._priority

    @priority.setter
    def priority(self, priority):
        r"""Sets the priority of this ListAssistAuthConfigsRequest.

        优先级。

        :param priority: The priority of this ListAssistAuthConfigsRequest.
        :type priority: int
        """
        self._priority = priority

    @property
    def keyword(self):
        r"""Gets the keyword of this ListAssistAuthConfigsRequest.

        模糊查询关键词。

        :return: The keyword of this ListAssistAuthConfigsRequest.
        :rtype: str
        """
        return self._keyword

    @keyword.setter
    def keyword(self, keyword):
        r"""Sets the keyword of this ListAssistAuthConfigsRequest.

        模糊查询关键词。

        :param keyword: The keyword of this ListAssistAuthConfigsRequest.
        :type keyword: str
        """
        self._keyword = keyword

    @property
    def offset(self):
        r"""Gets the offset of this ListAssistAuthConfigsRequest.

        用于分页查询，查询的起始记录序号，从0开始。

        :return: The offset of this ListAssistAuthConfigsRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListAssistAuthConfigsRequest.

        用于分页查询，查询的起始记录序号，从0开始。

        :param offset: The offset of this ListAssistAuthConfigsRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def limit(self):
        r"""Gets the limit of this ListAssistAuthConfigsRequest.

        用于分页查询，返回查询应用对象限制。取值范围1-100，默认值是20。

        :return: The limit of this ListAssistAuthConfigsRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListAssistAuthConfigsRequest.

        用于分页查询，返回查询应用对象限制。取值范围1-100，默认值是20。

        :param limit: The limit of this ListAssistAuthConfigsRequest.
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
        if not isinstance(other, ListAssistAuthConfigsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
