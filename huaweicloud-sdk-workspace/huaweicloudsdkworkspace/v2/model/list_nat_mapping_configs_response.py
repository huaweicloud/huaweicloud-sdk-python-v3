# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListNatMappingConfigsResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'site_id': 'str',
        'nat_on': 'bool',
        'vag_ips': 'list[str]',
        'nat_vag_maps': 'list[NatMappingConfig]',
        'internet_port_enabled': 'bool'
    }

    attribute_map = {
        'site_id': 'site_id',
        'nat_on': 'nat_on',
        'vag_ips': 'vag_ips',
        'nat_vag_maps': 'nat_vag_maps',
        'internet_port_enabled': 'internet_port_enabled'
    }

    def __init__(self, site_id=None, nat_on=None, vag_ips=None, nat_vag_maps=None, internet_port_enabled=None):
        r"""ListNatMappingConfigsResponse

        The model defined in huaweicloud sdk

        :param site_id: 站点ID。
        :type site_id: str
        :param nat_on: 是否开启nat映射。
        :type nat_on: bool
        :param vag_ips: vag Ip列表。
        :type vag_ips: list[str]
        :param nat_vag_maps: NAT映射配置表。
        :type nat_vag_maps: list[:class:`huaweicloudsdkworkspace.v2.NatMappingConfig`]
        :param internet_port_enabled: 根据部署形态在对应网络组件上放通9445端口
        :type internet_port_enabled: bool
        """
        
        super().__init__()

        self._site_id = None
        self._nat_on = None
        self._vag_ips = None
        self._nat_vag_maps = None
        self._internet_port_enabled = None
        self.discriminator = None

        if site_id is not None:
            self.site_id = site_id
        if nat_on is not None:
            self.nat_on = nat_on
        if vag_ips is not None:
            self.vag_ips = vag_ips
        if nat_vag_maps is not None:
            self.nat_vag_maps = nat_vag_maps
        if internet_port_enabled is not None:
            self.internet_port_enabled = internet_port_enabled

    @property
    def site_id(self):
        r"""Gets the site_id of this ListNatMappingConfigsResponse.

        站点ID。

        :return: The site_id of this ListNatMappingConfigsResponse.
        :rtype: str
        """
        return self._site_id

    @site_id.setter
    def site_id(self, site_id):
        r"""Sets the site_id of this ListNatMappingConfigsResponse.

        站点ID。

        :param site_id: The site_id of this ListNatMappingConfigsResponse.
        :type site_id: str
        """
        self._site_id = site_id

    @property
    def nat_on(self):
        r"""Gets the nat_on of this ListNatMappingConfigsResponse.

        是否开启nat映射。

        :return: The nat_on of this ListNatMappingConfigsResponse.
        :rtype: bool
        """
        return self._nat_on

    @nat_on.setter
    def nat_on(self, nat_on):
        r"""Sets the nat_on of this ListNatMappingConfigsResponse.

        是否开启nat映射。

        :param nat_on: The nat_on of this ListNatMappingConfigsResponse.
        :type nat_on: bool
        """
        self._nat_on = nat_on

    @property
    def vag_ips(self):
        r"""Gets the vag_ips of this ListNatMappingConfigsResponse.

        vag Ip列表。

        :return: The vag_ips of this ListNatMappingConfigsResponse.
        :rtype: list[str]
        """
        return self._vag_ips

    @vag_ips.setter
    def vag_ips(self, vag_ips):
        r"""Sets the vag_ips of this ListNatMappingConfigsResponse.

        vag Ip列表。

        :param vag_ips: The vag_ips of this ListNatMappingConfigsResponse.
        :type vag_ips: list[str]
        """
        self._vag_ips = vag_ips

    @property
    def nat_vag_maps(self):
        r"""Gets the nat_vag_maps of this ListNatMappingConfigsResponse.

        NAT映射配置表。

        :return: The nat_vag_maps of this ListNatMappingConfigsResponse.
        :rtype: list[:class:`huaweicloudsdkworkspace.v2.NatMappingConfig`]
        """
        return self._nat_vag_maps

    @nat_vag_maps.setter
    def nat_vag_maps(self, nat_vag_maps):
        r"""Sets the nat_vag_maps of this ListNatMappingConfigsResponse.

        NAT映射配置表。

        :param nat_vag_maps: The nat_vag_maps of this ListNatMappingConfigsResponse.
        :type nat_vag_maps: list[:class:`huaweicloudsdkworkspace.v2.NatMappingConfig`]
        """
        self._nat_vag_maps = nat_vag_maps

    @property
    def internet_port_enabled(self):
        r"""Gets the internet_port_enabled of this ListNatMappingConfigsResponse.

        根据部署形态在对应网络组件上放通9445端口

        :return: The internet_port_enabled of this ListNatMappingConfigsResponse.
        :rtype: bool
        """
        return self._internet_port_enabled

    @internet_port_enabled.setter
    def internet_port_enabled(self, internet_port_enabled):
        r"""Sets the internet_port_enabled of this ListNatMappingConfigsResponse.

        根据部署形态在对应网络组件上放通9445端口

        :param internet_port_enabled: The internet_port_enabled of this ListNatMappingConfigsResponse.
        :type internet_port_enabled: bool
        """
        self._internet_port_enabled = internet_port_enabled

    def to_dict(self):
        import warnings
        warnings.warn("ListNatMappingConfigsResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListNatMappingConfigsResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
