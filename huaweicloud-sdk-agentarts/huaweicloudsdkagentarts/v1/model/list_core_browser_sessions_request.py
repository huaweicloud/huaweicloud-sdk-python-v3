# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListCoreBrowserSessionsRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'browser_id': 'str',
        'limit': 'int',
        'offset': 'int',
        'sort_key': 'str',
        'sort_dir': 'str',
        'session_id': 'str',
        'status': 'str',
        'session_name': 'str'
    }

    attribute_map = {
        'browser_id': 'browser_id',
        'limit': 'limit',
        'offset': 'offset',
        'sort_key': 'sort_key',
        'sort_dir': 'sort_dir',
        'session_id': 'session_id',
        'status': 'status',
        'session_name': 'session_name'
    }

    def __init__(self, browser_id=None, limit=None, offset=None, sort_key=None, sort_dir=None, session_id=None, status=None, session_name=None):
        r"""ListCoreBrowserSessionsRequest

        The model defined in huaweicloud sdk

        :param browser_id: **参数解释：** 浏览器标识符，用于路由和 WebSocket 路径。 **取值范围：** 不涉及。
        :type browser_id: str
        :param limit: **参数解释：** 分页查询时每页返回的记录数量，用于控制单次查询返回的数据量。 **约束限制：** 不涉及。 **取值范围：** 正整数，取值范围为1-1000。 **默认取值：** 1000。
        :type limit: int
        :param offset: **参数解释：** 返回结果偏移量。 用于分页查询时指定返回结果的起始位置，表示从第几条记录开始返回。 **约束限制：** 必须为非负整数。 **取值范围：** 0-100000。 **默认取值：** 0。 
        :type offset: int
        :param sort_key: **参数解释：** 排序字段。 **约束限制：** 不涉及。 **取值范围：** - created_at：按创建时间排序。 - updated_at：按更新时间排序。 **默认取值：** created_at。
        :type sort_key: str
        :param sort_dir: **参数解释：** 排序方向。 **约束限制：** 不涉及。 **取值范围：** - asc：升序排列。 - desc：降序排列。  **默认取值：** desc。
        :type sort_dir: str
        :param session_id: **参数解释：** 会话的ID。 **约束限制：** 不涉及。 取值范围： 符合正则：^[a-zA-Z0-9_-]+$, 长度1~128。 **默认取值：** 不涉及。
        :type session_id: str
        :param status: **参数解释：** 会话状态。  **约束限制：** 不涉及。 **取值范围：** - RUNNING：运行中。 - TERMINATING：终止中。 - TERMINATED：已终止。 **默认取值：** 不涉及。
        :type status: str
        :param session_name: **参数解释：** 会话名称。 **约束限制：** 不涉及。 **取值范围：** 符合正则条件 ^[a-zA-Z0-9_-]+$，即仅允许字母、数字、中划线、下划线组成，字符长度 1-128。 **默认取值：** 不涉及。
        :type session_name: str
        """
        
        

        self._browser_id = None
        self._limit = None
        self._offset = None
        self._sort_key = None
        self._sort_dir = None
        self._session_id = None
        self._status = None
        self._session_name = None
        self.discriminator = None

        self.browser_id = browser_id
        if limit is not None:
            self.limit = limit
        if offset is not None:
            self.offset = offset
        if sort_key is not None:
            self.sort_key = sort_key
        if sort_dir is not None:
            self.sort_dir = sort_dir
        if session_id is not None:
            self.session_id = session_id
        if status is not None:
            self.status = status
        if session_name is not None:
            self.session_name = session_name

    @property
    def browser_id(self):
        r"""Gets the browser_id of this ListCoreBrowserSessionsRequest.

        **参数解释：** 浏览器标识符，用于路由和 WebSocket 路径。 **取值范围：** 不涉及。

        :return: The browser_id of this ListCoreBrowserSessionsRequest.
        :rtype: str
        """
        return self._browser_id

    @browser_id.setter
    def browser_id(self, browser_id):
        r"""Sets the browser_id of this ListCoreBrowserSessionsRequest.

        **参数解释：** 浏览器标识符，用于路由和 WebSocket 路径。 **取值范围：** 不涉及。

        :param browser_id: The browser_id of this ListCoreBrowserSessionsRequest.
        :type browser_id: str
        """
        self._browser_id = browser_id

    @property
    def limit(self):
        r"""Gets the limit of this ListCoreBrowserSessionsRequest.

        **参数解释：** 分页查询时每页返回的记录数量，用于控制单次查询返回的数据量。 **约束限制：** 不涉及。 **取值范围：** 正整数，取值范围为1-1000。 **默认取值：** 1000。

        :return: The limit of this ListCoreBrowserSessionsRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListCoreBrowserSessionsRequest.

        **参数解释：** 分页查询时每页返回的记录数量，用于控制单次查询返回的数据量。 **约束限制：** 不涉及。 **取值范围：** 正整数，取值范围为1-1000。 **默认取值：** 1000。

        :param limit: The limit of this ListCoreBrowserSessionsRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def offset(self):
        r"""Gets the offset of this ListCoreBrowserSessionsRequest.

        **参数解释：** 返回结果偏移量。 用于分页查询时指定返回结果的起始位置，表示从第几条记录开始返回。 **约束限制：** 必须为非负整数。 **取值范围：** 0-100000。 **默认取值：** 0。 

        :return: The offset of this ListCoreBrowserSessionsRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListCoreBrowserSessionsRequest.

        **参数解释：** 返回结果偏移量。 用于分页查询时指定返回结果的起始位置，表示从第几条记录开始返回。 **约束限制：** 必须为非负整数。 **取值范围：** 0-100000。 **默认取值：** 0。 

        :param offset: The offset of this ListCoreBrowserSessionsRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def sort_key(self):
        r"""Gets the sort_key of this ListCoreBrowserSessionsRequest.

        **参数解释：** 排序字段。 **约束限制：** 不涉及。 **取值范围：** - created_at：按创建时间排序。 - updated_at：按更新时间排序。 **默认取值：** created_at。

        :return: The sort_key of this ListCoreBrowserSessionsRequest.
        :rtype: str
        """
        return self._sort_key

    @sort_key.setter
    def sort_key(self, sort_key):
        r"""Sets the sort_key of this ListCoreBrowserSessionsRequest.

        **参数解释：** 排序字段。 **约束限制：** 不涉及。 **取值范围：** - created_at：按创建时间排序。 - updated_at：按更新时间排序。 **默认取值：** created_at。

        :param sort_key: The sort_key of this ListCoreBrowserSessionsRequest.
        :type sort_key: str
        """
        self._sort_key = sort_key

    @property
    def sort_dir(self):
        r"""Gets the sort_dir of this ListCoreBrowserSessionsRequest.

        **参数解释：** 排序方向。 **约束限制：** 不涉及。 **取值范围：** - asc：升序排列。 - desc：降序排列。  **默认取值：** desc。

        :return: The sort_dir of this ListCoreBrowserSessionsRequest.
        :rtype: str
        """
        return self._sort_dir

    @sort_dir.setter
    def sort_dir(self, sort_dir):
        r"""Sets the sort_dir of this ListCoreBrowserSessionsRequest.

        **参数解释：** 排序方向。 **约束限制：** 不涉及。 **取值范围：** - asc：升序排列。 - desc：降序排列。  **默认取值：** desc。

        :param sort_dir: The sort_dir of this ListCoreBrowserSessionsRequest.
        :type sort_dir: str
        """
        self._sort_dir = sort_dir

    @property
    def session_id(self):
        r"""Gets the session_id of this ListCoreBrowserSessionsRequest.

        **参数解释：** 会话的ID。 **约束限制：** 不涉及。 取值范围： 符合正则：^[a-zA-Z0-9_-]+$, 长度1~128。 **默认取值：** 不涉及。

        :return: The session_id of this ListCoreBrowserSessionsRequest.
        :rtype: str
        """
        return self._session_id

    @session_id.setter
    def session_id(self, session_id):
        r"""Sets the session_id of this ListCoreBrowserSessionsRequest.

        **参数解释：** 会话的ID。 **约束限制：** 不涉及。 取值范围： 符合正则：^[a-zA-Z0-9_-]+$, 长度1~128。 **默认取值：** 不涉及。

        :param session_id: The session_id of this ListCoreBrowserSessionsRequest.
        :type session_id: str
        """
        self._session_id = session_id

    @property
    def status(self):
        r"""Gets the status of this ListCoreBrowserSessionsRequest.

        **参数解释：** 会话状态。  **约束限制：** 不涉及。 **取值范围：** - RUNNING：运行中。 - TERMINATING：终止中。 - TERMINATED：已终止。 **默认取值：** 不涉及。

        :return: The status of this ListCoreBrowserSessionsRequest.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ListCoreBrowserSessionsRequest.

        **参数解释：** 会话状态。  **约束限制：** 不涉及。 **取值范围：** - RUNNING：运行中。 - TERMINATING：终止中。 - TERMINATED：已终止。 **默认取值：** 不涉及。

        :param status: The status of this ListCoreBrowserSessionsRequest.
        :type status: str
        """
        self._status = status

    @property
    def session_name(self):
        r"""Gets the session_name of this ListCoreBrowserSessionsRequest.

        **参数解释：** 会话名称。 **约束限制：** 不涉及。 **取值范围：** 符合正则条件 ^[a-zA-Z0-9_-]+$，即仅允许字母、数字、中划线、下划线组成，字符长度 1-128。 **默认取值：** 不涉及。

        :return: The session_name of this ListCoreBrowserSessionsRequest.
        :rtype: str
        """
        return self._session_name

    @session_name.setter
    def session_name(self, session_name):
        r"""Sets the session_name of this ListCoreBrowserSessionsRequest.

        **参数解释：** 会话名称。 **约束限制：** 不涉及。 **取值范围：** 符合正则条件 ^[a-zA-Z0-9_-]+$，即仅允许字母、数字、中划线、下划线组成，字符长度 1-128。 **默认取值：** 不涉及。

        :param session_name: The session_name of this ListCoreBrowserSessionsRequest.
        :type session_name: str
        """
        self._session_name = session_name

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
        if not isinstance(other, ListCoreBrowserSessionsRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
