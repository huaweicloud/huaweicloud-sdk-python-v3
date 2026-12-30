# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListUsersImpersonationBearerTokensRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'state': 'str',
        'search': 'str',
        'offset': 'int',
        'limit': 'int'
    }

    attribute_map = {
        'state': 'state',
        'search': 'search',
        'offset': 'offset',
        'limit': 'limit'
    }

    def __init__(self, state=None, search=None, offset=None, limit=None):
        r"""ListUsersImpersonationBearerTokensRequest

        The model defined in huaweicloud sdk

        :param state: **参数解释：** 状态 all 所有状态 active 活跃，未过期 inactive 非活跃，失效的。
        :type state: str
        :param search: **参数解释：** 检索内容
        :type search: str
        :param offset: **参数解释：** 偏移量，从0开始。
        :type offset: int
        :param limit: **参数解释：** 返回数量。
        :type limit: int
        """
        
        

        self._state = None
        self._search = None
        self._offset = None
        self._limit = None
        self.discriminator = None

        if state is not None:
            self.state = state
        if search is not None:
            self.search = search
        if offset is not None:
            self.offset = offset
        if limit is not None:
            self.limit = limit

    @property
    def state(self):
        r"""Gets the state of this ListUsersImpersonationBearerTokensRequest.

        **参数解释：** 状态 all 所有状态 active 活跃，未过期 inactive 非活跃，失效的。

        :return: The state of this ListUsersImpersonationBearerTokensRequest.
        :rtype: str
        """
        return self._state

    @state.setter
    def state(self, state):
        r"""Sets the state of this ListUsersImpersonationBearerTokensRequest.

        **参数解释：** 状态 all 所有状态 active 活跃，未过期 inactive 非活跃，失效的。

        :param state: The state of this ListUsersImpersonationBearerTokensRequest.
        :type state: str
        """
        self._state = state

    @property
    def search(self):
        r"""Gets the search of this ListUsersImpersonationBearerTokensRequest.

        **参数解释：** 检索内容

        :return: The search of this ListUsersImpersonationBearerTokensRequest.
        :rtype: str
        """
        return self._search

    @search.setter
    def search(self, search):
        r"""Sets the search of this ListUsersImpersonationBearerTokensRequest.

        **参数解释：** 检索内容

        :param search: The search of this ListUsersImpersonationBearerTokensRequest.
        :type search: str
        """
        self._search = search

    @property
    def offset(self):
        r"""Gets the offset of this ListUsersImpersonationBearerTokensRequest.

        **参数解释：** 偏移量，从0开始。

        :return: The offset of this ListUsersImpersonationBearerTokensRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListUsersImpersonationBearerTokensRequest.

        **参数解释：** 偏移量，从0开始。

        :param offset: The offset of this ListUsersImpersonationBearerTokensRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def limit(self):
        r"""Gets the limit of this ListUsersImpersonationBearerTokensRequest.

        **参数解释：** 返回数量。

        :return: The limit of this ListUsersImpersonationBearerTokensRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListUsersImpersonationBearerTokensRequest.

        **参数解释：** 返回数量。

        :param limit: The limit of this ListUsersImpersonationBearerTokensRequest.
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
        if not isinstance(other, ListUsersImpersonationBearerTokensRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
