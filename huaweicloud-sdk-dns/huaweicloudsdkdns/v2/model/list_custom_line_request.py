# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListCustomLineRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'line_id': 'str',
        'name': 'str',
        'limit': 'int',
        'offset': 'int',
        'show_detail': 'bool',
        'status': 'str',
        'ip': 'str'
    }

    attribute_map = {
        'line_id': 'line_id',
        'name': 'name',
        'limit': 'limit',
        'offset': 'offset',
        'show_detail': 'show_detail',
        'status': 'status',
        'ip': 'ip'
    }

    def __init__(self, line_id=None, name=None, limit=None, offset=None, show_detail=None, status=None, ip=None):
        r"""ListCustomLineRequest

        The model defined in huaweicloud sdk

        :param line_id: **参数解释：** 解析线路ID。 获取方式：通过查询自定义线路（ListCustomLine）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type line_id: str
        :param name: **参数解释：** 解析线路名称。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type name: str
        :param limit: **参数解释：** 分页查询时配置每页返回的资源个数。 **约束限制：** 当查询详细信息时（show_detail为true），取值范围为0~100，取值一般为10、20、50；当查询概要信息时（show_detail为false），取值范围为0~3000。 **取值范围：** 0~100（查询详细信息时）；0~3000（查询概要信息时）。 **默认取值：** 100（查询详细信息时）；3000（查询概要信息时）。
        :type limit: int
        :param offset: **参数解释：** 分页查询起始偏移量，表示从偏移量的下一个资源开始查询。 **约束限制：** 与limit参数配合实现分页查询。 **取值范围：** 0~2147483647。 **默认取值：** 0
        :type offset: int
        :param show_detail: **参数解释：** 是否查询详细信息。 **约束限制：** 不涉及。 **取值范围：** - true：是，查询详细信息。 - false：否，查询概要信息。  **默认取值：** true
        :type show_detail: bool
        :param status: **参数解释：** 资源状态。 **约束限制：** 不涉及。 **取值范围：** - ACTIVE：正常 - PENDING_CREATE：创建中 - PENDING_UPDATE：更新中 - PENDING_DELETE：删除中 - PENDING_FREEZE：冻结中 - FREEZE：冻结 - ERROR：失败  **默认取值：** 不涉及。
        :type status: str
        :param ip: **参数解释：** IP地址范围。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type ip: str
        """
        
        

        self._line_id = None
        self._name = None
        self._limit = None
        self._offset = None
        self._show_detail = None
        self._status = None
        self._ip = None
        self.discriminator = None

        if line_id is not None:
            self.line_id = line_id
        if name is not None:
            self.name = name
        if limit is not None:
            self.limit = limit
        if offset is not None:
            self.offset = offset
        if show_detail is not None:
            self.show_detail = show_detail
        if status is not None:
            self.status = status
        if ip is not None:
            self.ip = ip

    @property
    def line_id(self):
        r"""Gets the line_id of this ListCustomLineRequest.

        **参数解释：** 解析线路ID。 获取方式：通过查询自定义线路（ListCustomLine）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The line_id of this ListCustomLineRequest.
        :rtype: str
        """
        return self._line_id

    @line_id.setter
    def line_id(self, line_id):
        r"""Sets the line_id of this ListCustomLineRequest.

        **参数解释：** 解析线路ID。 获取方式：通过查询自定义线路（ListCustomLine）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param line_id: The line_id of this ListCustomLineRequest.
        :type line_id: str
        """
        self._line_id = line_id

    @property
    def name(self):
        r"""Gets the name of this ListCustomLineRequest.

        **参数解释：** 解析线路名称。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The name of this ListCustomLineRequest.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ListCustomLineRequest.

        **参数解释：** 解析线路名称。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param name: The name of this ListCustomLineRequest.
        :type name: str
        """
        self._name = name

    @property
    def limit(self):
        r"""Gets the limit of this ListCustomLineRequest.

        **参数解释：** 分页查询时配置每页返回的资源个数。 **约束限制：** 当查询详细信息时（show_detail为true），取值范围为0~100，取值一般为10、20、50；当查询概要信息时（show_detail为false），取值范围为0~3000。 **取值范围：** 0~100（查询详细信息时）；0~3000（查询概要信息时）。 **默认取值：** 100（查询详细信息时）；3000（查询概要信息时）。

        :return: The limit of this ListCustomLineRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListCustomLineRequest.

        **参数解释：** 分页查询时配置每页返回的资源个数。 **约束限制：** 当查询详细信息时（show_detail为true），取值范围为0~100，取值一般为10、20、50；当查询概要信息时（show_detail为false），取值范围为0~3000。 **取值范围：** 0~100（查询详细信息时）；0~3000（查询概要信息时）。 **默认取值：** 100（查询详细信息时）；3000（查询概要信息时）。

        :param limit: The limit of this ListCustomLineRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def offset(self):
        r"""Gets the offset of this ListCustomLineRequest.

        **参数解释：** 分页查询起始偏移量，表示从偏移量的下一个资源开始查询。 **约束限制：** 与limit参数配合实现分页查询。 **取值范围：** 0~2147483647。 **默认取值：** 0

        :return: The offset of this ListCustomLineRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListCustomLineRequest.

        **参数解释：** 分页查询起始偏移量，表示从偏移量的下一个资源开始查询。 **约束限制：** 与limit参数配合实现分页查询。 **取值范围：** 0~2147483647。 **默认取值：** 0

        :param offset: The offset of this ListCustomLineRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def show_detail(self):
        r"""Gets the show_detail of this ListCustomLineRequest.

        **参数解释：** 是否查询详细信息。 **约束限制：** 不涉及。 **取值范围：** - true：是，查询详细信息。 - false：否，查询概要信息。  **默认取值：** true

        :return: The show_detail of this ListCustomLineRequest.
        :rtype: bool
        """
        return self._show_detail

    @show_detail.setter
    def show_detail(self, show_detail):
        r"""Sets the show_detail of this ListCustomLineRequest.

        **参数解释：** 是否查询详细信息。 **约束限制：** 不涉及。 **取值范围：** - true：是，查询详细信息。 - false：否，查询概要信息。  **默认取值：** true

        :param show_detail: The show_detail of this ListCustomLineRequest.
        :type show_detail: bool
        """
        self._show_detail = show_detail

    @property
    def status(self):
        r"""Gets the status of this ListCustomLineRequest.

        **参数解释：** 资源状态。 **约束限制：** 不涉及。 **取值范围：** - ACTIVE：正常 - PENDING_CREATE：创建中 - PENDING_UPDATE：更新中 - PENDING_DELETE：删除中 - PENDING_FREEZE：冻结中 - FREEZE：冻结 - ERROR：失败  **默认取值：** 不涉及。

        :return: The status of this ListCustomLineRequest.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ListCustomLineRequest.

        **参数解释：** 资源状态。 **约束限制：** 不涉及。 **取值范围：** - ACTIVE：正常 - PENDING_CREATE：创建中 - PENDING_UPDATE：更新中 - PENDING_DELETE：删除中 - PENDING_FREEZE：冻结中 - FREEZE：冻结 - ERROR：失败  **默认取值：** 不涉及。

        :param status: The status of this ListCustomLineRequest.
        :type status: str
        """
        self._status = status

    @property
    def ip(self):
        r"""Gets the ip of this ListCustomLineRequest.

        **参数解释：** IP地址范围。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The ip of this ListCustomLineRequest.
        :rtype: str
        """
        return self._ip

    @ip.setter
    def ip(self, ip):
        r"""Sets the ip of this ListCustomLineRequest.

        **参数解释：** IP地址范围。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param ip: The ip of this ListCustomLineRequest.
        :type ip: str
        """
        self._ip = ip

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
        if not isinstance(other, ListCustomLineRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
