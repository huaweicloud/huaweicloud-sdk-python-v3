# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListPrivateZonesRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'type': 'str',
        'limit': 'int',
        'marker': 'str',
        'offset': 'int',
        'tags': 'str',
        'name': 'str',
        'id': 'str',
        'status': 'str',
        'search_mode': 'str',
        'sort_key': 'str',
        'sort_dir': 'str',
        'enterprise_project_id': 'str',
        'router_id': 'str',
        'shared_status': 'str'
    }

    attribute_map = {
        'type': 'type',
        'limit': 'limit',
        'marker': 'marker',
        'offset': 'offset',
        'tags': 'tags',
        'name': 'name',
        'id': 'id',
        'status': 'status',
        'search_mode': 'search_mode',
        'sort_key': 'sort_key',
        'sort_dir': 'sort_dir',
        'enterprise_project_id': 'enterprise_project_id',
        'router_id': 'router_id',
        'shared_status': 'shared_status'
    }

    def __init__(self, type=None, limit=None, marker=None, offset=None, tags=None, name=None, id=None, status=None, search_mode=None, sort_key=None, sort_dir=None, enterprise_project_id=None, router_id=None, shared_status=None):
        r"""ListPrivateZonesRequest

        The model defined in huaweicloud sdk

        :param type: **参数解释：** 待查询域名的类型。 **约束限制：** 不涉及。 **取值范围：** - private：内网域名  **默认取值：** 不涉及。
        :type type: str
        :param limit: **参数解释：** 分页查询时配置每页返回的资源个数。 **约束限制：** 不涉及。 **取值范围：** 0~500。 **默认取值：** 500
        :type limit: int
        :param marker: **参数解释：** 分页查询的起始资源ID。 获取方式：从上一页查询结果中最后一个资源的ID获取。 - 查询第一页时，设置为空。 - 查询下一页时，设置为上一页最后一条资源的ID。  **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type marker: str
        :param offset: **参数解释：** 分页查询起始偏移量，表示从偏移量的下一个资源开始查询。 **约束限制：** 当设置marker不为空时，以marker为分页起始标识，offset不生效。 **取值范围：** 0~2147483647。 **默认取值：** 0
        :type offset: int
        :param tags: **参数解释：** 内网域名的标签，包括标签键和标签值。 取值格式：key1,value1|key2,value2。该字段为字符串，按key1,value1|key2,value2格式表示多个标签，每个标签含key（标签键，必选）和value（标签值，可选），用于资源标签的分类管理与筛选。 **约束限制：** - 多个标签之间用“|”分开，每个标签的键值用英文逗号“,”相隔。 - 多个标签之间为“与”的关系。 - 搜索模式为精确搜索。如果资源标签值value是以&amp;ast;开头时，则按照&amp;ast;后面的值全模糊匹配。 - 最多可以查询20个标签。  **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type tags: str
        :param name: **参数解释：** 域名。 搜索模式默认为模糊搜索。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type name: str
        :param id: **参数解释：** 域名ID。 获取方式：通过查询内网域名列表（ListPrivateZones）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type id: str
        :param status: **参数解释：** 内网域名状态。 **约束限制：** 不涉及。 **取值范围：** - ACTIVE：正常 - PENDING_CREATE：创建中 - PENDING_UPDATE：更新中 - PENDING_DELETE：删除中 - PENDING_FREEZE：冻结中 - FREEZE：冻结 - ILLEGAL：违规冻结 - POLICE：公安冻结 - PENDING_DISABLE：暂停中 - DISABLE：暂停 - ERROR：失败  **默认取值：** 不涉及。
        :type status: str
        :param search_mode: **参数解释：** 查询条件搜索模式。 **约束限制：** 不涉及。 **取值范围：** - like：模糊搜索 - equal：精确搜索  **默认取值：** 不涉及。
        :type search_mode: str
        :param sort_key: **参数解释：** 查询结果中域名列表的排序字段。 **约束限制：** 不涉及。 **取值范围：** - name：域名 - created_at：创建时间 - updated_at：更新时间  **默认取值：** created_at
        :type sort_key: str
        :param sort_dir: **参数解释：** 查询结果中域名列表的排序方式。 **约束限制：** 不涉及。 **取值范围：** - desc：降序排序 - asc：升序排序  **默认取值：** desc
        :type sort_dir: str
        :param enterprise_project_id: **参数解释：** 域名所属的企业项目ID。可以使用该字段过滤企业项目下的域名。 获取方式：通过查询企业项目列表接口获取。 **约束限制：** 不涉及。 **取值范围：** 最大长度36字节，带“-”连字符的UUID格式，或者是字符串“0”。“0”表示默认企业项目。 **默认取值：** 0
        :type enterprise_project_id: str
        :param router_id: **参数解释：** 关联VPC的ID。 获取方式：通过查询虚拟私有云VPC列表接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type router_id: str
        :param shared_status: **参数解释：** 查询共享状态的过滤条件，用于按资源归属筛选内网域名。 **约束限制：** - 当该参数传空或不传时，默认查询本账号创建的内网域名。 - 使用该参数可查询共享的内网域名列表或与ID（id）参数配合使用查询具体的内网域名。 - 使用该参数过滤时，仅支持以limit和marker参数进行分页查询。  **取值范围：** - sharedwithme：查询其他账号共享给本账号的内网域名。  **默认取值：** 不涉及。
        :type shared_status: str
        """
        
        

        self._type = None
        self._limit = None
        self._marker = None
        self._offset = None
        self._tags = None
        self._name = None
        self._id = None
        self._status = None
        self._search_mode = None
        self._sort_key = None
        self._sort_dir = None
        self._enterprise_project_id = None
        self._router_id = None
        self._shared_status = None
        self.discriminator = None

        self.type = type
        if limit is not None:
            self.limit = limit
        if marker is not None:
            self.marker = marker
        if offset is not None:
            self.offset = offset
        if tags is not None:
            self.tags = tags
        if name is not None:
            self.name = name
        if id is not None:
            self.id = id
        if status is not None:
            self.status = status
        if search_mode is not None:
            self.search_mode = search_mode
        if sort_key is not None:
            self.sort_key = sort_key
        if sort_dir is not None:
            self.sort_dir = sort_dir
        if enterprise_project_id is not None:
            self.enterprise_project_id = enterprise_project_id
        if router_id is not None:
            self.router_id = router_id
        if shared_status is not None:
            self.shared_status = shared_status

    @property
    def type(self):
        r"""Gets the type of this ListPrivateZonesRequest.

        **参数解释：** 待查询域名的类型。 **约束限制：** 不涉及。 **取值范围：** - private：内网域名  **默认取值：** 不涉及。

        :return: The type of this ListPrivateZonesRequest.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this ListPrivateZonesRequest.

        **参数解释：** 待查询域名的类型。 **约束限制：** 不涉及。 **取值范围：** - private：内网域名  **默认取值：** 不涉及。

        :param type: The type of this ListPrivateZonesRequest.
        :type type: str
        """
        self._type = type

    @property
    def limit(self):
        r"""Gets the limit of this ListPrivateZonesRequest.

        **参数解释：** 分页查询时配置每页返回的资源个数。 **约束限制：** 不涉及。 **取值范围：** 0~500。 **默认取值：** 500

        :return: The limit of this ListPrivateZonesRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListPrivateZonesRequest.

        **参数解释：** 分页查询时配置每页返回的资源个数。 **约束限制：** 不涉及。 **取值范围：** 0~500。 **默认取值：** 500

        :param limit: The limit of this ListPrivateZonesRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def marker(self):
        r"""Gets the marker of this ListPrivateZonesRequest.

        **参数解释：** 分页查询的起始资源ID。 获取方式：从上一页查询结果中最后一个资源的ID获取。 - 查询第一页时，设置为空。 - 查询下一页时，设置为上一页最后一条资源的ID。  **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The marker of this ListPrivateZonesRequest.
        :rtype: str
        """
        return self._marker

    @marker.setter
    def marker(self, marker):
        r"""Sets the marker of this ListPrivateZonesRequest.

        **参数解释：** 分页查询的起始资源ID。 获取方式：从上一页查询结果中最后一个资源的ID获取。 - 查询第一页时，设置为空。 - 查询下一页时，设置为上一页最后一条资源的ID。  **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param marker: The marker of this ListPrivateZonesRequest.
        :type marker: str
        """
        self._marker = marker

    @property
    def offset(self):
        r"""Gets the offset of this ListPrivateZonesRequest.

        **参数解释：** 分页查询起始偏移量，表示从偏移量的下一个资源开始查询。 **约束限制：** 当设置marker不为空时，以marker为分页起始标识，offset不生效。 **取值范围：** 0~2147483647。 **默认取值：** 0

        :return: The offset of this ListPrivateZonesRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListPrivateZonesRequest.

        **参数解释：** 分页查询起始偏移量，表示从偏移量的下一个资源开始查询。 **约束限制：** 当设置marker不为空时，以marker为分页起始标识，offset不生效。 **取值范围：** 0~2147483647。 **默认取值：** 0

        :param offset: The offset of this ListPrivateZonesRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def tags(self):
        r"""Gets the tags of this ListPrivateZonesRequest.

        **参数解释：** 内网域名的标签，包括标签键和标签值。 取值格式：key1,value1|key2,value2。该字段为字符串，按key1,value1|key2,value2格式表示多个标签，每个标签含key（标签键，必选）和value（标签值，可选），用于资源标签的分类管理与筛选。 **约束限制：** - 多个标签之间用“|”分开，每个标签的键值用英文逗号“,”相隔。 - 多个标签之间为“与”的关系。 - 搜索模式为精确搜索。如果资源标签值value是以&ast;开头时，则按照&ast;后面的值全模糊匹配。 - 最多可以查询20个标签。  **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The tags of this ListPrivateZonesRequest.
        :rtype: str
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this ListPrivateZonesRequest.

        **参数解释：** 内网域名的标签，包括标签键和标签值。 取值格式：key1,value1|key2,value2。该字段为字符串，按key1,value1|key2,value2格式表示多个标签，每个标签含key（标签键，必选）和value（标签值，可选），用于资源标签的分类管理与筛选。 **约束限制：** - 多个标签之间用“|”分开，每个标签的键值用英文逗号“,”相隔。 - 多个标签之间为“与”的关系。 - 搜索模式为精确搜索。如果资源标签值value是以&ast;开头时，则按照&ast;后面的值全模糊匹配。 - 最多可以查询20个标签。  **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param tags: The tags of this ListPrivateZonesRequest.
        :type tags: str
        """
        self._tags = tags

    @property
    def name(self):
        r"""Gets the name of this ListPrivateZonesRequest.

        **参数解释：** 域名。 搜索模式默认为模糊搜索。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The name of this ListPrivateZonesRequest.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ListPrivateZonesRequest.

        **参数解释：** 域名。 搜索模式默认为模糊搜索。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param name: The name of this ListPrivateZonesRequest.
        :type name: str
        """
        self._name = name

    @property
    def id(self):
        r"""Gets the id of this ListPrivateZonesRequest.

        **参数解释：** 域名ID。 获取方式：通过查询内网域名列表（ListPrivateZones）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The id of this ListPrivateZonesRequest.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this ListPrivateZonesRequest.

        **参数解释：** 域名ID。 获取方式：通过查询内网域名列表（ListPrivateZones）接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param id: The id of this ListPrivateZonesRequest.
        :type id: str
        """
        self._id = id

    @property
    def status(self):
        r"""Gets the status of this ListPrivateZonesRequest.

        **参数解释：** 内网域名状态。 **约束限制：** 不涉及。 **取值范围：** - ACTIVE：正常 - PENDING_CREATE：创建中 - PENDING_UPDATE：更新中 - PENDING_DELETE：删除中 - PENDING_FREEZE：冻结中 - FREEZE：冻结 - ILLEGAL：违规冻结 - POLICE：公安冻结 - PENDING_DISABLE：暂停中 - DISABLE：暂停 - ERROR：失败  **默认取值：** 不涉及。

        :return: The status of this ListPrivateZonesRequest.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ListPrivateZonesRequest.

        **参数解释：** 内网域名状态。 **约束限制：** 不涉及。 **取值范围：** - ACTIVE：正常 - PENDING_CREATE：创建中 - PENDING_UPDATE：更新中 - PENDING_DELETE：删除中 - PENDING_FREEZE：冻结中 - FREEZE：冻结 - ILLEGAL：违规冻结 - POLICE：公安冻结 - PENDING_DISABLE：暂停中 - DISABLE：暂停 - ERROR：失败  **默认取值：** 不涉及。

        :param status: The status of this ListPrivateZonesRequest.
        :type status: str
        """
        self._status = status

    @property
    def search_mode(self):
        r"""Gets the search_mode of this ListPrivateZonesRequest.

        **参数解释：** 查询条件搜索模式。 **约束限制：** 不涉及。 **取值范围：** - like：模糊搜索 - equal：精确搜索  **默认取值：** 不涉及。

        :return: The search_mode of this ListPrivateZonesRequest.
        :rtype: str
        """
        return self._search_mode

    @search_mode.setter
    def search_mode(self, search_mode):
        r"""Sets the search_mode of this ListPrivateZonesRequest.

        **参数解释：** 查询条件搜索模式。 **约束限制：** 不涉及。 **取值范围：** - like：模糊搜索 - equal：精确搜索  **默认取值：** 不涉及。

        :param search_mode: The search_mode of this ListPrivateZonesRequest.
        :type search_mode: str
        """
        self._search_mode = search_mode

    @property
    def sort_key(self):
        r"""Gets the sort_key of this ListPrivateZonesRequest.

        **参数解释：** 查询结果中域名列表的排序字段。 **约束限制：** 不涉及。 **取值范围：** - name：域名 - created_at：创建时间 - updated_at：更新时间  **默认取值：** created_at

        :return: The sort_key of this ListPrivateZonesRequest.
        :rtype: str
        """
        return self._sort_key

    @sort_key.setter
    def sort_key(self, sort_key):
        r"""Sets the sort_key of this ListPrivateZonesRequest.

        **参数解释：** 查询结果中域名列表的排序字段。 **约束限制：** 不涉及。 **取值范围：** - name：域名 - created_at：创建时间 - updated_at：更新时间  **默认取值：** created_at

        :param sort_key: The sort_key of this ListPrivateZonesRequest.
        :type sort_key: str
        """
        self._sort_key = sort_key

    @property
    def sort_dir(self):
        r"""Gets the sort_dir of this ListPrivateZonesRequest.

        **参数解释：** 查询结果中域名列表的排序方式。 **约束限制：** 不涉及。 **取值范围：** - desc：降序排序 - asc：升序排序  **默认取值：** desc

        :return: The sort_dir of this ListPrivateZonesRequest.
        :rtype: str
        """
        return self._sort_dir

    @sort_dir.setter
    def sort_dir(self, sort_dir):
        r"""Sets the sort_dir of this ListPrivateZonesRequest.

        **参数解释：** 查询结果中域名列表的排序方式。 **约束限制：** 不涉及。 **取值范围：** - desc：降序排序 - asc：升序排序  **默认取值：** desc

        :param sort_dir: The sort_dir of this ListPrivateZonesRequest.
        :type sort_dir: str
        """
        self._sort_dir = sort_dir

    @property
    def enterprise_project_id(self):
        r"""Gets the enterprise_project_id of this ListPrivateZonesRequest.

        **参数解释：** 域名所属的企业项目ID。可以使用该字段过滤企业项目下的域名。 获取方式：通过查询企业项目列表接口获取。 **约束限制：** 不涉及。 **取值范围：** 最大长度36字节，带“-”连字符的UUID格式，或者是字符串“0”。“0”表示默认企业项目。 **默认取值：** 0

        :return: The enterprise_project_id of this ListPrivateZonesRequest.
        :rtype: str
        """
        return self._enterprise_project_id

    @enterprise_project_id.setter
    def enterprise_project_id(self, enterprise_project_id):
        r"""Sets the enterprise_project_id of this ListPrivateZonesRequest.

        **参数解释：** 域名所属的企业项目ID。可以使用该字段过滤企业项目下的域名。 获取方式：通过查询企业项目列表接口获取。 **约束限制：** 不涉及。 **取值范围：** 最大长度36字节，带“-”连字符的UUID格式，或者是字符串“0”。“0”表示默认企业项目。 **默认取值：** 0

        :param enterprise_project_id: The enterprise_project_id of this ListPrivateZonesRequest.
        :type enterprise_project_id: str
        """
        self._enterprise_project_id = enterprise_project_id

    @property
    def router_id(self):
        r"""Gets the router_id of this ListPrivateZonesRequest.

        **参数解释：** 关联VPC的ID。 获取方式：通过查询虚拟私有云VPC列表接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The router_id of this ListPrivateZonesRequest.
        :rtype: str
        """
        return self._router_id

    @router_id.setter
    def router_id(self, router_id):
        r"""Sets the router_id of this ListPrivateZonesRequest.

        **参数解释：** 关联VPC的ID。 获取方式：通过查询虚拟私有云VPC列表接口获取。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param router_id: The router_id of this ListPrivateZonesRequest.
        :type router_id: str
        """
        self._router_id = router_id

    @property
    def shared_status(self):
        r"""Gets the shared_status of this ListPrivateZonesRequest.

        **参数解释：** 查询共享状态的过滤条件，用于按资源归属筛选内网域名。 **约束限制：** - 当该参数传空或不传时，默认查询本账号创建的内网域名。 - 使用该参数可查询共享的内网域名列表或与ID（id）参数配合使用查询具体的内网域名。 - 使用该参数过滤时，仅支持以limit和marker参数进行分页查询。  **取值范围：** - sharedwithme：查询其他账号共享给本账号的内网域名。  **默认取值：** 不涉及。

        :return: The shared_status of this ListPrivateZonesRequest.
        :rtype: str
        """
        return self._shared_status

    @shared_status.setter
    def shared_status(self, shared_status):
        r"""Sets the shared_status of this ListPrivateZonesRequest.

        **参数解释：** 查询共享状态的过滤条件，用于按资源归属筛选内网域名。 **约束限制：** - 当该参数传空或不传时，默认查询本账号创建的内网域名。 - 使用该参数可查询共享的内网域名列表或与ID（id）参数配合使用查询具体的内网域名。 - 使用该参数过滤时，仅支持以limit和marker参数进行分页查询。  **取值范围：** - sharedwithme：查询其他账号共享给本账号的内网域名。  **默认取值：** 不涉及。

        :param shared_status: The shared_status of this ListPrivateZonesRequest.
        :type shared_status: str
        """
        self._shared_status = shared_status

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
        if not isinstance(other, ListPrivateZonesRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
