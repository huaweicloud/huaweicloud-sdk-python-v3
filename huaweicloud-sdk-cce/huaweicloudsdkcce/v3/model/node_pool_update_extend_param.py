# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NodePoolUpdateExtendParam:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'agency_name': 'str',
        'alpha_cce_pre_install': 'str',
        'alpha_cce_post_install': 'str',
        'spot_price': 'str',
        'security_reinforcement_type': 'str',
        'alpha_cce_node_image_id': 'str',
        'enabled_ces_monitoring': 'bool'
    }

    attribute_map = {
        'agency_name': 'agency_name',
        'alpha_cce_pre_install': 'alpha.cce/preInstall',
        'alpha_cce_post_install': 'alpha.cce/postInstall',
        'spot_price': 'spotPrice',
        'security_reinforcement_type': 'securityReinforcementType',
        'alpha_cce_node_image_id': 'alpha.cce/NodeImageID',
        'enabled_ces_monitoring': 'enabledCESMonitoring'
    }

    def __init__(self, agency_name=None, alpha_cce_pre_install=None, alpha_cce_post_install=None, spot_price=None, security_reinforcement_type=None, alpha_cce_node_image_id=None, enabled_ces_monitoring=None):
        r"""NodePoolUpdateExtendParam

        The model defined in huaweicloud sdk

        :param agency_name: **参数解释**： 委托的名称。 委托是由租户管理员在统一身份认证服务（Identity and AccessManagement，IAM）上创建的，可以为CCE节点提供访问云服务器的临时凭证。 **约束限制**： 作为响应参数仅在创建节点传入时返回该字段。 **取值范围：** 不涉及 **默认取值：** 不涉及
        :type agency_name: str
        :param alpha_cce_pre_install: **参数解释**： 安装前执行脚本。 输入的值需要经过Base64编码，方法如下：   &#x60;&#x60;&#x60;   echo -n \&quot;待编码内容\&quot; | base64   &#x60;&#x60;&#x60;   **约束限制**：  安装前/后执行脚本统一计算字符，转码后的字符总数不能超过10240。  **取值范围：**  不涉及  **默认取值：**  不涉及
        :type alpha_cce_pre_install: str
        :param alpha_cce_post_install: **参数解释**： 安装后执行脚本。 输入的值需要经过Base64编码，方法如下：   &#x60;&#x60;&#x60;   echo -n \&quot;待编码内容\&quot; | base64   &#x60;&#x60;&#x60;  **约束限制**： 安装前/后执行脚本统一计算字符，转码后的字符总数不能超过10240。 **取值范围：** 不涉及 **默认取值：** 不涉及
        :type alpha_cce_post_install: str
        :param spot_price: **参数解释**： 用户愿意为竞价实例每小时支付的最高价格。 **约束限制**： - 仅billingMode&#x3D;0且marketType&#x3D;spot时，该参数设置后生效。 - 当billingMode&#x3D;0且marketType&#x3D;spot时，如果不传递spotPrice，默认使用按需购买的价格作为竞价。 - spotPrice需要小于等于按需价格并大于等于云服务器市场价格。  **取值范围：** 不涉及 **默认取值：** 不涉及
        :type spot_price: str
        :param security_reinforcement_type: **参数解释**： 指定节点安全加固类型，当前仅支持HCE2.0镜像等保2.0三级安全加固。 等保加固会对身份鉴别、访问控制、安全审计、入侵防范、恶意代码防范进行检查并加固。[详情请参见[Huawei Cloud EulerOS 2.0等保2.0三级版镜像概述](https://support.huaweicloud.com/productdesc-hce/hce_sec_0001.html)。](tag:hws) 若未指定此参数，则尝试用原有的值补全。如：原先HCE2.0镜像已配置安全加固，更新节点池时未指定此参数，则仍旧保持安全加固配置，若要取消，需显式指定参数值为\&quot;null\&quot;。 **约束限制**： 不涉及 **取值范围**： - 空值：表示不开启等保加固 - cybersecurity：表示开启等保加固  **默认取值**： 不涉及
        :type security_reinforcement_type: str
        :param alpha_cce_node_image_id: **参数解释**： 节点自定义镜像ID，从IMS控制台获取，需要使用自定义镜像时用此参数。 **约束限制**： 不涉及 [&gt; - 若指定了extendParam中的securityReinforcementType参数为cybersecurity，节点将开启安全等保加固功能，则节点的操作系统类型必须使用HCE2.0。](tag:hws)  **取值范围**： 不涉及 **默认取值**： 不涉及
        :type alpha_cce_node_image_id: str
        :param enabled_ces_monitoring: **参数解释**： 是否开启云监控（CES）。开启后，节点安装完成时将自动安装 CES Agent，用户可在 CES 控制台查看主机监控指标和告警。  **约束限制**： - 该配置仅在镜像已内置 UniAgent 时生效。部分公共镜像已内置，[例如 Huawei Cloud EulerOS 2.0、Ubuntu 22.04 等，](tag:hws,hws_hk)私有镜像需用户自行内置。 - 更新节点池时，该配置仅对新扩容的节点生效；存量节点需通过重置或滚动升级方式生效。  **取值范围**： - true：开启 CES 监控 - false：关闭 CES 监控  **默认取值**： false
        :type enabled_ces_monitoring: bool
        """
        
        

        self._agency_name = None
        self._alpha_cce_pre_install = None
        self._alpha_cce_post_install = None
        self._spot_price = None
        self._security_reinforcement_type = None
        self._alpha_cce_node_image_id = None
        self._enabled_ces_monitoring = None
        self.discriminator = None

        if agency_name is not None:
            self.agency_name = agency_name
        if alpha_cce_pre_install is not None:
            self.alpha_cce_pre_install = alpha_cce_pre_install
        if alpha_cce_post_install is not None:
            self.alpha_cce_post_install = alpha_cce_post_install
        if spot_price is not None:
            self.spot_price = spot_price
        if security_reinforcement_type is not None:
            self.security_reinforcement_type = security_reinforcement_type
        if alpha_cce_node_image_id is not None:
            self.alpha_cce_node_image_id = alpha_cce_node_image_id
        if enabled_ces_monitoring is not None:
            self.enabled_ces_monitoring = enabled_ces_monitoring

    @property
    def agency_name(self):
        r"""Gets the agency_name of this NodePoolUpdateExtendParam.

        **参数解释**： 委托的名称。 委托是由租户管理员在统一身份认证服务（Identity and AccessManagement，IAM）上创建的，可以为CCE节点提供访问云服务器的临时凭证。 **约束限制**： 作为响应参数仅在创建节点传入时返回该字段。 **取值范围：** 不涉及 **默认取值：** 不涉及

        :return: The agency_name of this NodePoolUpdateExtendParam.
        :rtype: str
        """
        return self._agency_name

    @agency_name.setter
    def agency_name(self, agency_name):
        r"""Sets the agency_name of this NodePoolUpdateExtendParam.

        **参数解释**： 委托的名称。 委托是由租户管理员在统一身份认证服务（Identity and AccessManagement，IAM）上创建的，可以为CCE节点提供访问云服务器的临时凭证。 **约束限制**： 作为响应参数仅在创建节点传入时返回该字段。 **取值范围：** 不涉及 **默认取值：** 不涉及

        :param agency_name: The agency_name of this NodePoolUpdateExtendParam.
        :type agency_name: str
        """
        self._agency_name = agency_name

    @property
    def alpha_cce_pre_install(self):
        r"""Gets the alpha_cce_pre_install of this NodePoolUpdateExtendParam.

        **参数解释**： 安装前执行脚本。 输入的值需要经过Base64编码，方法如下：   ```   echo -n \"待编码内容\" | base64   ```   **约束限制**：  安装前/后执行脚本统一计算字符，转码后的字符总数不能超过10240。  **取值范围：**  不涉及  **默认取值：**  不涉及

        :return: The alpha_cce_pre_install of this NodePoolUpdateExtendParam.
        :rtype: str
        """
        return self._alpha_cce_pre_install

    @alpha_cce_pre_install.setter
    def alpha_cce_pre_install(self, alpha_cce_pre_install):
        r"""Sets the alpha_cce_pre_install of this NodePoolUpdateExtendParam.

        **参数解释**： 安装前执行脚本。 输入的值需要经过Base64编码，方法如下：   ```   echo -n \"待编码内容\" | base64   ```   **约束限制**：  安装前/后执行脚本统一计算字符，转码后的字符总数不能超过10240。  **取值范围：**  不涉及  **默认取值：**  不涉及

        :param alpha_cce_pre_install: The alpha_cce_pre_install of this NodePoolUpdateExtendParam.
        :type alpha_cce_pre_install: str
        """
        self._alpha_cce_pre_install = alpha_cce_pre_install

    @property
    def alpha_cce_post_install(self):
        r"""Gets the alpha_cce_post_install of this NodePoolUpdateExtendParam.

        **参数解释**： 安装后执行脚本。 输入的值需要经过Base64编码，方法如下：   ```   echo -n \"待编码内容\" | base64   ```  **约束限制**： 安装前/后执行脚本统一计算字符，转码后的字符总数不能超过10240。 **取值范围：** 不涉及 **默认取值：** 不涉及

        :return: The alpha_cce_post_install of this NodePoolUpdateExtendParam.
        :rtype: str
        """
        return self._alpha_cce_post_install

    @alpha_cce_post_install.setter
    def alpha_cce_post_install(self, alpha_cce_post_install):
        r"""Sets the alpha_cce_post_install of this NodePoolUpdateExtendParam.

        **参数解释**： 安装后执行脚本。 输入的值需要经过Base64编码，方法如下：   ```   echo -n \"待编码内容\" | base64   ```  **约束限制**： 安装前/后执行脚本统一计算字符，转码后的字符总数不能超过10240。 **取值范围：** 不涉及 **默认取值：** 不涉及

        :param alpha_cce_post_install: The alpha_cce_post_install of this NodePoolUpdateExtendParam.
        :type alpha_cce_post_install: str
        """
        self._alpha_cce_post_install = alpha_cce_post_install

    @property
    def spot_price(self):
        r"""Gets the spot_price of this NodePoolUpdateExtendParam.

        **参数解释**： 用户愿意为竞价实例每小时支付的最高价格。 **约束限制**： - 仅billingMode=0且marketType=spot时，该参数设置后生效。 - 当billingMode=0且marketType=spot时，如果不传递spotPrice，默认使用按需购买的价格作为竞价。 - spotPrice需要小于等于按需价格并大于等于云服务器市场价格。  **取值范围：** 不涉及 **默认取值：** 不涉及

        :return: The spot_price of this NodePoolUpdateExtendParam.
        :rtype: str
        """
        return self._spot_price

    @spot_price.setter
    def spot_price(self, spot_price):
        r"""Sets the spot_price of this NodePoolUpdateExtendParam.

        **参数解释**： 用户愿意为竞价实例每小时支付的最高价格。 **约束限制**： - 仅billingMode=0且marketType=spot时，该参数设置后生效。 - 当billingMode=0且marketType=spot时，如果不传递spotPrice，默认使用按需购买的价格作为竞价。 - spotPrice需要小于等于按需价格并大于等于云服务器市场价格。  **取值范围：** 不涉及 **默认取值：** 不涉及

        :param spot_price: The spot_price of this NodePoolUpdateExtendParam.
        :type spot_price: str
        """
        self._spot_price = spot_price

    @property
    def security_reinforcement_type(self):
        r"""Gets the security_reinforcement_type of this NodePoolUpdateExtendParam.

        **参数解释**： 指定节点安全加固类型，当前仅支持HCE2.0镜像等保2.0三级安全加固。 等保加固会对身份鉴别、访问控制、安全审计、入侵防范、恶意代码防范进行检查并加固。[详情请参见[Huawei Cloud EulerOS 2.0等保2.0三级版镜像概述](https://support.huaweicloud.com/productdesc-hce/hce_sec_0001.html)。](tag:hws) 若未指定此参数，则尝试用原有的值补全。如：原先HCE2.0镜像已配置安全加固，更新节点池时未指定此参数，则仍旧保持安全加固配置，若要取消，需显式指定参数值为\"null\"。 **约束限制**： 不涉及 **取值范围**： - 空值：表示不开启等保加固 - cybersecurity：表示开启等保加固  **默认取值**： 不涉及

        :return: The security_reinforcement_type of this NodePoolUpdateExtendParam.
        :rtype: str
        """
        return self._security_reinforcement_type

    @security_reinforcement_type.setter
    def security_reinforcement_type(self, security_reinforcement_type):
        r"""Sets the security_reinforcement_type of this NodePoolUpdateExtendParam.

        **参数解释**： 指定节点安全加固类型，当前仅支持HCE2.0镜像等保2.0三级安全加固。 等保加固会对身份鉴别、访问控制、安全审计、入侵防范、恶意代码防范进行检查并加固。[详情请参见[Huawei Cloud EulerOS 2.0等保2.0三级版镜像概述](https://support.huaweicloud.com/productdesc-hce/hce_sec_0001.html)。](tag:hws) 若未指定此参数，则尝试用原有的值补全。如：原先HCE2.0镜像已配置安全加固，更新节点池时未指定此参数，则仍旧保持安全加固配置，若要取消，需显式指定参数值为\"null\"。 **约束限制**： 不涉及 **取值范围**： - 空值：表示不开启等保加固 - cybersecurity：表示开启等保加固  **默认取值**： 不涉及

        :param security_reinforcement_type: The security_reinforcement_type of this NodePoolUpdateExtendParam.
        :type security_reinforcement_type: str
        """
        self._security_reinforcement_type = security_reinforcement_type

    @property
    def alpha_cce_node_image_id(self):
        r"""Gets the alpha_cce_node_image_id of this NodePoolUpdateExtendParam.

        **参数解释**： 节点自定义镜像ID，从IMS控制台获取，需要使用自定义镜像时用此参数。 **约束限制**： 不涉及 [> - 若指定了extendParam中的securityReinforcementType参数为cybersecurity，节点将开启安全等保加固功能，则节点的操作系统类型必须使用HCE2.0。](tag:hws)  **取值范围**： 不涉及 **默认取值**： 不涉及

        :return: The alpha_cce_node_image_id of this NodePoolUpdateExtendParam.
        :rtype: str
        """
        return self._alpha_cce_node_image_id

    @alpha_cce_node_image_id.setter
    def alpha_cce_node_image_id(self, alpha_cce_node_image_id):
        r"""Sets the alpha_cce_node_image_id of this NodePoolUpdateExtendParam.

        **参数解释**： 节点自定义镜像ID，从IMS控制台获取，需要使用自定义镜像时用此参数。 **约束限制**： 不涉及 [> - 若指定了extendParam中的securityReinforcementType参数为cybersecurity，节点将开启安全等保加固功能，则节点的操作系统类型必须使用HCE2.0。](tag:hws)  **取值范围**： 不涉及 **默认取值**： 不涉及

        :param alpha_cce_node_image_id: The alpha_cce_node_image_id of this NodePoolUpdateExtendParam.
        :type alpha_cce_node_image_id: str
        """
        self._alpha_cce_node_image_id = alpha_cce_node_image_id

    @property
    def enabled_ces_monitoring(self):
        r"""Gets the enabled_ces_monitoring of this NodePoolUpdateExtendParam.

        **参数解释**： 是否开启云监控（CES）。开启后，节点安装完成时将自动安装 CES Agent，用户可在 CES 控制台查看主机监控指标和告警。  **约束限制**： - 该配置仅在镜像已内置 UniAgent 时生效。部分公共镜像已内置，[例如 Huawei Cloud EulerOS 2.0、Ubuntu 22.04 等，](tag:hws,hws_hk)私有镜像需用户自行内置。 - 更新节点池时，该配置仅对新扩容的节点生效；存量节点需通过重置或滚动升级方式生效。  **取值范围**： - true：开启 CES 监控 - false：关闭 CES 监控  **默认取值**： false

        :return: The enabled_ces_monitoring of this NodePoolUpdateExtendParam.
        :rtype: bool
        """
        return self._enabled_ces_monitoring

    @enabled_ces_monitoring.setter
    def enabled_ces_monitoring(self, enabled_ces_monitoring):
        r"""Sets the enabled_ces_monitoring of this NodePoolUpdateExtendParam.

        **参数解释**： 是否开启云监控（CES）。开启后，节点安装完成时将自动安装 CES Agent，用户可在 CES 控制台查看主机监控指标和告警。  **约束限制**： - 该配置仅在镜像已内置 UniAgent 时生效。部分公共镜像已内置，[例如 Huawei Cloud EulerOS 2.0、Ubuntu 22.04 等，](tag:hws,hws_hk)私有镜像需用户自行内置。 - 更新节点池时，该配置仅对新扩容的节点生效；存量节点需通过重置或滚动升级方式生效。  **取值范围**： - true：开启 CES 监控 - false：关闭 CES 监控  **默认取值**： false

        :param enabled_ces_monitoring: The enabled_ces_monitoring of this NodePoolUpdateExtendParam.
        :type enabled_ces_monitoring: bool
        """
        self._enabled_ces_monitoring = enabled_ces_monitoring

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
        if not isinstance(other, NodePoolUpdateExtendParam):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
