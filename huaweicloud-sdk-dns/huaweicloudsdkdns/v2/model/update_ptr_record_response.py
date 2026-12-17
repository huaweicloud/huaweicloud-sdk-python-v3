# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdatePtrRecordResponse(SdkResponse):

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
        'ptrdname': 'str',
        'description': 'str',
        'ttl': 'int',
        'address': 'str',
        'status': 'str',
        'action': 'str',
        'links': 'PageLink'
    }

    attribute_map = {
        'id': 'id',
        'ptrdname': 'ptrdname',
        'description': 'description',
        'ttl': 'ttl',
        'address': 'address',
        'status': 'status',
        'action': 'action',
        'links': 'links'
    }

    def __init__(self, id=None, ptrdname=None, description=None, ttl=None, address=None, status=None, action=None, links=None):
        r"""UpdatePtrRecordResponse

        The model defined in huaweicloud sdk

        :param id: **参数解释：** 反向解析记录的ID。 **取值范围：** 格式形如{region}:{floatingip_id}。
        :type id: str
        :param ptrdname: **参数解释：** 反向解析记录对应的域名。 **取值范围：** 不涉及。
        :type ptrdname: str
        :param description: **参数解释：** 对反向解析记录的描述。 **取值范围：** 不涉及。
        :type description: str
        :param ttl: **参数解释：** 反向解析记录在本地DNS服务器的缓存时间，缓存时间越长更新生效越慢，以秒为单位。 **取值范围：** 1~2147483647。
        :type ttl: int
        :param address: **参数解释：** 弹性公网IP的IP地址。 **取值范围：** 不涉及。
        :type address: str
        :param status: **参数解释：** 资源状态。 **取值范围：** - ACTIVE：正常 - PENDING_CREATE：创建中 - PENDING_UPDATE：更新中 - PENDING_DELETE：删除中 - PENDING_FREEZE：冻结中 - FREEZE：冻结 - ILLEGAL：违规冻结 - POLICE：公安冻结 - ERROR：失败
        :type status: str
        :param action: **参数解释：** 对该资源的当前操作。 **取值范围：** - CREATE：创建操作 - UPDATE：更新操作 - DELETE：删除操作 - NONE：无操作
        :type action: str
        :param links: 
        :type links: :class:`huaweicloudsdkdns.v2.PageLink`
        """
        
        super().__init__()

        self._id = None
        self._ptrdname = None
        self._description = None
        self._ttl = None
        self._address = None
        self._status = None
        self._action = None
        self._links = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if ptrdname is not None:
            self.ptrdname = ptrdname
        if description is not None:
            self.description = description
        if ttl is not None:
            self.ttl = ttl
        if address is not None:
            self.address = address
        if status is not None:
            self.status = status
        if action is not None:
            self.action = action
        if links is not None:
            self.links = links

    @property
    def id(self):
        r"""Gets the id of this UpdatePtrRecordResponse.

        **参数解释：** 反向解析记录的ID。 **取值范围：** 格式形如{region}:{floatingip_id}。

        :return: The id of this UpdatePtrRecordResponse.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this UpdatePtrRecordResponse.

        **参数解释：** 反向解析记录的ID。 **取值范围：** 格式形如{region}:{floatingip_id}。

        :param id: The id of this UpdatePtrRecordResponse.
        :type id: str
        """
        self._id = id

    @property
    def ptrdname(self):
        r"""Gets the ptrdname of this UpdatePtrRecordResponse.

        **参数解释：** 反向解析记录对应的域名。 **取值范围：** 不涉及。

        :return: The ptrdname of this UpdatePtrRecordResponse.
        :rtype: str
        """
        return self._ptrdname

    @ptrdname.setter
    def ptrdname(self, ptrdname):
        r"""Sets the ptrdname of this UpdatePtrRecordResponse.

        **参数解释：** 反向解析记录对应的域名。 **取值范围：** 不涉及。

        :param ptrdname: The ptrdname of this UpdatePtrRecordResponse.
        :type ptrdname: str
        """
        self._ptrdname = ptrdname

    @property
    def description(self):
        r"""Gets the description of this UpdatePtrRecordResponse.

        **参数解释：** 对反向解析记录的描述。 **取值范围：** 不涉及。

        :return: The description of this UpdatePtrRecordResponse.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this UpdatePtrRecordResponse.

        **参数解释：** 对反向解析记录的描述。 **取值范围：** 不涉及。

        :param description: The description of this UpdatePtrRecordResponse.
        :type description: str
        """
        self._description = description

    @property
    def ttl(self):
        r"""Gets the ttl of this UpdatePtrRecordResponse.

        **参数解释：** 反向解析记录在本地DNS服务器的缓存时间，缓存时间越长更新生效越慢，以秒为单位。 **取值范围：** 1~2147483647。

        :return: The ttl of this UpdatePtrRecordResponse.
        :rtype: int
        """
        return self._ttl

    @ttl.setter
    def ttl(self, ttl):
        r"""Sets the ttl of this UpdatePtrRecordResponse.

        **参数解释：** 反向解析记录在本地DNS服务器的缓存时间，缓存时间越长更新生效越慢，以秒为单位。 **取值范围：** 1~2147483647。

        :param ttl: The ttl of this UpdatePtrRecordResponse.
        :type ttl: int
        """
        self._ttl = ttl

    @property
    def address(self):
        r"""Gets the address of this UpdatePtrRecordResponse.

        **参数解释：** 弹性公网IP的IP地址。 **取值范围：** 不涉及。

        :return: The address of this UpdatePtrRecordResponse.
        :rtype: str
        """
        return self._address

    @address.setter
    def address(self, address):
        r"""Sets the address of this UpdatePtrRecordResponse.

        **参数解释：** 弹性公网IP的IP地址。 **取值范围：** 不涉及。

        :param address: The address of this UpdatePtrRecordResponse.
        :type address: str
        """
        self._address = address

    @property
    def status(self):
        r"""Gets the status of this UpdatePtrRecordResponse.

        **参数解释：** 资源状态。 **取值范围：** - ACTIVE：正常 - PENDING_CREATE：创建中 - PENDING_UPDATE：更新中 - PENDING_DELETE：删除中 - PENDING_FREEZE：冻结中 - FREEZE：冻结 - ILLEGAL：违规冻结 - POLICE：公安冻结 - ERROR：失败

        :return: The status of this UpdatePtrRecordResponse.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this UpdatePtrRecordResponse.

        **参数解释：** 资源状态。 **取值范围：** - ACTIVE：正常 - PENDING_CREATE：创建中 - PENDING_UPDATE：更新中 - PENDING_DELETE：删除中 - PENDING_FREEZE：冻结中 - FREEZE：冻结 - ILLEGAL：违规冻结 - POLICE：公安冻结 - ERROR：失败

        :param status: The status of this UpdatePtrRecordResponse.
        :type status: str
        """
        self._status = status

    @property
    def action(self):
        r"""Gets the action of this UpdatePtrRecordResponse.

        **参数解释：** 对该资源的当前操作。 **取值范围：** - CREATE：创建操作 - UPDATE：更新操作 - DELETE：删除操作 - NONE：无操作

        :return: The action of this UpdatePtrRecordResponse.
        :rtype: str
        """
        return self._action

    @action.setter
    def action(self, action):
        r"""Sets the action of this UpdatePtrRecordResponse.

        **参数解释：** 对该资源的当前操作。 **取值范围：** - CREATE：创建操作 - UPDATE：更新操作 - DELETE：删除操作 - NONE：无操作

        :param action: The action of this UpdatePtrRecordResponse.
        :type action: str
        """
        self._action = action

    @property
    def links(self):
        r"""Gets the links of this UpdatePtrRecordResponse.

        :return: The links of this UpdatePtrRecordResponse.
        :rtype: :class:`huaweicloudsdkdns.v2.PageLink`
        """
        return self._links

    @links.setter
    def links(self, links):
        r"""Sets the links of this UpdatePtrRecordResponse.

        :param links: The links of this UpdatePtrRecordResponse.
        :type links: :class:`huaweicloudsdkdns.v2.PageLink`
        """
        self._links = links

    def to_dict(self):
        import warnings
        warnings.warn("UpdatePtrRecordResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, UpdatePtrRecordResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
